"""Reclassify archived articles across the 17-category taxonomy with lock and override support."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.build_index import build_all_indexes
from scripts.common import (
    ArticleRecord,
    classify_article,
    compute_author_boilerplate_tags,
    dump_frontmatter,
    iter_articles,
    load_categories,
    normalize_url,
    sha256_text,
)


def _load_overrides(path: Path | None, valid_cat_ids: set[str]) -> tuple[dict[str, str], dict[str, str]]:
    """Load JSON overrides mapping source_url or relative path -> target category ID."""
    if path is None:
        return {}, {}
    if not path.exists():
        raise FileNotFoundError(f"Overrides 文件不存在: {path}")
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError(f"Overrides 文件必须为 JSON 对象 (dict): {path}")

    by_url: dict[str, str] = {}
    by_rel: dict[str, str] = {}
    for key, target_cat in raw.items():
        cat = str(target_cat or "").strip()
        if cat not in valid_cat_ids:
            raise ValueError(f"Overrides 中的目标分类无效: {key!r} -> {cat!r}")
        k_str = str(key).strip()
        if k_str.startswith(("http://", "https://")):
            by_url[normalize_url(k_str)] = cat
        else:
            rel_norm = k_str.replace("\\", "/").strip("/")
            by_rel[rel_norm] = cat
    return by_url, by_rel


def _ensure_category_dirs_and_cleanup(articles_dir: Path, categories: list[dict[str, Any]]) -> dict[str, Any]:
    """Ensure all configured category dirs have .gitkeep, clean empty non-bundle dirs & legacy 08-mobile-iot."""
    valid_ids = [str(c["id"]) for c in categories if str(c.get("id") or "").strip()]
    created_gitkeep: list[str] = []
    removed_empty_dirs: list[str] = []
    removed_legacy_dirs: list[str] = []

    for cat_id in valid_ids:
        cat_dir = articles_dir / cat_id
        cat_dir.mkdir(parents=True, exist_ok=True)
        gitkeep = cat_dir / ".gitkeep"
        if not gitkeep.exists():
            gitkeep.write_text("", encoding="utf-8")
            created_gitkeep.append(cat_id)

    # Remove empty non-bundle subdirectories (no files anywhere inside)
    if articles_dir.exists():
        for cat_dir in sorted(articles_dir.iterdir()):
            if not cat_dir.is_dir():
                continue
            for sub in sorted(cat_dir.iterdir()):
                if not sub.is_dir():
                    continue
                has_any_file = any(p.is_file() for p in sub.rglob("*"))
                if not has_any_file:
                    shutil.rmtree(sub, ignore_errors=True)
                    removed_empty_dirs.append(f"{cat_dir.name}/{sub.name}")

        # Remove legacy 08-mobile-iot directory if it contains no articles
        legacy_dir = articles_dir / "08-mobile-iot"
        if legacy_dir.is_dir():
            has_articles = any(legacy_dir.glob("*/index.md"))
            if not has_articles:
                shutil.rmtree(legacy_dir, ignore_errors=True)
                removed_legacy_dirs.append("08-mobile-iot")

    return {
        "created_gitkeep": created_gitkeep,
        "removed_empty_dirs": removed_empty_dirs,
        "removed_legacy_dirs": removed_legacy_dirs,
    }


def _resolve_target_bundle_dir(articles_dir: Path, target_cat: str, bundle_name: str, source_url: str) -> Path:
    candidate = articles_dir / target_cat / bundle_name
    if not candidate.exists():
        return candidate
    suffix = sha256_text(source_url or bundle_name)[-6:]
    candidate_with_suffix = articles_dir / target_cat / f"{bundle_name}-{suffix}"
    if not candidate_with_suffix.exists():
        return candidate_with_suffix
    counter = 2
    while True:
        alt = articles_dir / target_cat / f"{bundle_name}-{suffix}-{counter}"
        if not alt.exists():
            return alt
        counter += 1


def reclassify_repo(
    repo_root: Path = REPO_ROOT,
    *,
    apply: bool = False,
    overrides_path: Path | None = None,
    ignore_lock: bool = False,
    limit: int | None = None,
    skip_index: bool = False,
) -> dict[str, Any]:
    """Evaluate (and optionally apply) 17-category reclassification across archived articles."""
    config_dir = repo_root / "config"
    articles_dir = repo_root / "articles"
    categories = load_categories(config_dir)
    valid_cat_ids = {str(c["id"]) for c in categories if str(c.get("id") or "").strip()}

    override_by_url, override_by_rel = _load_overrides(overrides_path, valid_cat_ids)

    all_records = iter_articles(articles_dir)
    author_boilerplate_map = compute_author_boilerplate_tags(all_records)

    records_to_process: list[ArticleRecord] = all_records[:limit] if (limit is not None and limit >= 0) else all_records

    before_counts: Counter[str] = Counter()
    after_counts: Counter[str] = Counter()
    transition_matrix: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))

    transitions: list[dict[str, Any]] = []
    skipped_locked: list[dict[str, str]] = []
    queue_uncategorized: list[dict[str, Any]] = []
    queue_low_margin: list[dict[str, Any]] = []
    queue_legacy_mobile_iot: list[dict[str, Any]] = []
    queue_high_risk: list[dict[str, Any]] = []

    moved_count = 0
    unchanged_count = 0
    override_count = 0

    for rec in records_to_process:
        old_cat = rec.category_dir
        meta = dict(rec.meta)
        before_counts[old_cat] += 1

        rel_bundle = rec.article_dir.relative_to(repo_root).as_posix()
        rel_index = rec.index_path.relative_to(repo_root).as_posix()
        src_url = str(meta.get("source_url") or "").strip()
        norm_src = normalize_url(src_url) if src_url else ""
        title = str(meta.get("title") or "").strip()
        author = str(meta.get("author") or "").strip()
        tags = meta.get("tags") if isinstance(meta.get("tags"), list) else []
        summary = str(meta.get("summary") or "").strip()

        if (meta.get("category_locked") is True) and not ignore_lock:
            after_counts[old_cat] += 1
            unchanged_count += 1
            transition_matrix[old_cat][old_cat] += 1
            skipped_locked.append({"rel_path": rel_index, "category": old_cat, "title": title})
            continue

        bp_tags = author_boilerplate_map.get(author, set())
        result = classify_article(
            title=title,
            tags=[str(t) for t in tags],
            summary=summary,
            body=rec.body,
            categories=categories,
            author=author,
            boilerplate_tags=bp_tags,
        )

        via_override = False
        target_cat = result.category
        if norm_src and norm_src in override_by_url:
            target_cat = override_by_url[norm_src]
            via_override = True
        elif rel_bundle in override_by_rel:
            target_cat = override_by_rel[rel_bundle]
            via_override = True
        elif rel_index in override_by_rel:
            target_cat = override_by_rel[rel_index]
            via_override = True

        if via_override:
            override_count += 1

        after_counts[target_cat] += 1
        transition_matrix[old_cat][target_cat] += 1

        old_meta_cat = str(meta.get("category") or "").strip()
        needs_move = target_cat != old_cat
        needs_meta_fix = target_cat != old_meta_cat

        new_rel_index = rel_index
        if apply and (needs_move or needs_meta_fix):
            if needs_move:
                dest_dir = _resolve_target_bundle_dir(articles_dir, target_cat, rec.article_dir.name, norm_src)
                dest_dir.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(rec.article_dir), str(dest_dir))
                dest_index = dest_dir / "index.md"
            else:
                dest_index = rec.index_path

            meta["category"] = target_cat
            dest_index.write_text(dump_frontmatter(meta, rec.body), encoding="utf-8")
            new_rel_index = dest_index.relative_to(repo_root).as_posix()

        if needs_move or needs_meta_fix:
            moved_count += 1
            transitions.append(
                {
                    "old_category": old_cat,
                    "new_category": target_cat,
                    "old_path": rel_index,
                    "new_path": new_rel_index,
                    "title": title,
                    "author": author,
                    "source_url": src_url,
                    "confidence": result.confidence,
                    "margin": result.margin,
                    "arbitration_reason": result.arbitration_reason,
                    "via_override": via_override,
                }
            )
        else:
            unchanged_count += 1

        entry_diag = {
            "rel_path": new_rel_index if apply else rel_index,
            "old_category": old_cat,
            "target_category": target_cat,
            "title": title,
            "author": author,
            "source_url": src_url,
            "summary": summary[:160],
            "confidence": result.confidence,
            "margin": result.margin,
            "security_score": result.security_score,
            "non_security_score": result.non_security_score,
            "arbitration_reason": result.arbitration_reason,
            "review_reasons": result.review_reasons,
            "via_override": via_override,
        }
        if not via_override:
            if target_cat == "99-uncategorized":
                queue_uncategorized.append(entry_diag)
            if result.needs_review and target_cat != "99-uncategorized":
                queue_low_margin.append(entry_diag)
            if old_cat == "08-mobile-iot":
                queue_legacy_mobile_iot.append(entry_diag)
            if (
                target_cat in {"06-cloud-container", "09-ai-llm-security", "12-cryptography", "13-network-system", "14-hardware-iot-ics"}
                or (target_cat in {"80-dev-ops", "81-essays-life"} and old_cat not in {"99-uncategorized", "80-dev-ops", "81-essays-life"})
            ):
                queue_high_risk.append(entry_diag)

    cleanup_info: dict[str, Any] = {}
    if apply:
        cleanup_info = _ensure_category_dirs_and_cleanup(articles_dir, categories)
        if not skip_index:
            build_all_indexes(repo_root)

    return {
        "dry_run": not apply,
        "total_processed": len(records_to_process),
        "total_corpus": len(all_records),
        "moved_count": moved_count,
        "unchanged_count": unchanged_count,
        "skipped_locked_count": len(skipped_locked),
        "override_count": override_count,
        "before_counts": dict(sorted(before_counts.items())),
        "after_counts": dict(sorted(after_counts.items())),
        "transition_matrix": {k: dict(sorted(v.items())) for k, v in sorted(transition_matrix.items())},
        "skipped_locked": skipped_locked,
        "transitions": transitions,
        "review_queues": {
            "uncategorized": queue_uncategorized,
            "low_margin": queue_low_margin,
            "legacy_mobile_iot": queue_legacy_mobile_iot,
            "high_risk_targets": queue_high_risk,
        },
        "cleanup": cleanup_info,
    }


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="按 17 分类体系对已归档文章执行重分类（默认 --dry-run 预览）"
    )
    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument("--dry-run", action="store_true", help="仅预览重分类计划，不移动目录或修改 index.md（默认）")
    mode_group.add_argument("--apply", action="store_true", help="执行物理目录迁移与 Frontmatter category 更新")
    parser.add_argument("--overrides", type=Path, help="人工复核覆盖映射 JSON 文件（source_url 或相对路径 -> 分类 ID）")
    parser.add_argument("--ignore-lock", action="store_true", help="忽略 Frontmatter 中的 category_locked: true 锁定")
    parser.add_argument("--report", type=Path, help="输出 JSON 汇总与复核队列报告到指定路径")
    parser.add_argument("--limit", type=int, default=None, help="仅处理前 N 篇文章（用于测试或分阶段试跑）")
    parser.add_argument("--skip-index", action="store_true", help="执行 --apply 后不自动重建 README.md 与 indexes/*.md")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    apply_mode = bool(args.apply)

    result = reclassify_repo(
        REPO_ROOT,
        apply=apply_mode,
        overrides_path=args.overrides,
        ignore_lock=args.ignore_lock,
        limit=args.limit,
        skip_index=args.skip_index,
    )

    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    mode_label = "APPLY" if apply_mode else "DRY-RUN"
    total = result["total_processed"]
    uncat = result["after_counts"].get("99-uncategorized", 0)
    uncat_pct = (uncat / total * 100.0) if total else 0.0
    print(
        f"[{mode_label}] 共处理 {total} 篇文章 | 需迁移: {result['moved_count']} | "
        f"保持不变: {result['unchanged_count']} | 锁定跳过: {result['skipped_locked_count']} | "
        f"人工覆盖: {result['override_count']} | 99-uncategorized: {uncat} ({uncat_pct:.2f}%)"
    )
    print("目标分类分布：")
    for cat_id, cnt in sorted(result["after_counts"].items()):
        pct = (cnt / total * 100.0) if total else 0.0
        print(f"  {cat_id:<24} {cnt:>5} ({pct:>5.2f}%)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
