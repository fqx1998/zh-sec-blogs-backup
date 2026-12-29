---
title: JavaScript混淆与babel逆向
author: jht3
blog_name: jht3の个人站
blog_url: https://jht3qaq.github.io/
source_url: https://jht3qaq.github.io/2023/12/31/JavaScript%E6%B7%B7%E6%B7%86%E4%B8%8Ebabel%E9%80%86%E5%90%91
published_at: '2023-12-31'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- AST
- JavaScript
- babel
- obfuscator
summary: babel怎么去混淆?都有哪些坑爹特性?
license: 版权归原作者所有
content_hash: sha256:018c7a39f3e7f27a4338d583b90a6c012e170c3b2cbc31e5968b83db56e7c3e7
---

> **原文标题**：JavaScript混淆与babel逆向
> **作者 / 博客**：jht3（[jht3の个人站](https://jht3qaq.github.io/)）
> **原文链接**：<https://jht3qaq.github.io/2023/12/31/JavaScript%E6%B7%B7%E6%B7%86%E4%B8%8Ebabel%E9%80%86%E5%90%91>
> **发布日期**：2023-12-31 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 1. 前言

babel是逆向js的一大利器，对于不了解使用babel逆向javascript的我推荐看以下这篇文章：
[逆向进阶，利用 AST 技术还原 JavaScript 混淆代码](https://mp.weixin.qq.com/s/fIbPuNMs5FRADJE5MOZXgA)

其中也有一些很有用的网站：
[AST explorer](https://astexplorer.net/)：可以在线解析AST树，在分析代码的过程中很有帮助，使用时记得在网站顶部把编译器换成`@babel/parser`。
[@babel/types文档](https://www.babeljs.cn/docs/babel-types)：查babel的node名称和属性基本上就靠他了。
[Babel 插件手册](https://github.com/jamiebuilds/babel-handbook/blob/master/translations/zh-Hans/plugin-handbook.md)：介绍了如何使用babel进行AST转换。

但是在实际使用中，由于babel的特性/bug比较多，逆向过程中会有很多问题，所以才有了这么一篇踩坑文章。

## 2. babel特性

由于在AST转换过程中直接给node赋值无法自动修改node中包含的引用，所以要在path上使用`replaceWith`函数进行替换node，但是这个`replaceWith`函数本身就有很多特性，所以会在使用的时候有很多意料之外的情况，具体来说他会：

- 在`replaceWtih`后不会删去原来node包含的引用(references、referenced和referencePaths)
- `replaceWith`增加的新节点不一定会添加引用(没有仔细测试，貌似如果一个node经过两次clone他就无法在replaceWith时增加引用?)
- 同样`replaceWith`也不会更新`constantViolations`

同时traverse也会有一些神奇的特性，比如在使用`path.traverse`的时候，不会遍历到path节点，这就会导致有时候traverse结果和想象中的不一样。

总之我们在使用babel进行逆向去混淆的过程中一定要仔细处理node中包含的引用，否则ast中错误的reference会对后续的去混淆造成影响，无论是存在无效的reference（导致节点始终在被引用的状态，且遍历reference时node可能无效）还是缺少reference（在根据reference处理node时可能会造成某些node遗漏未被处理）。

### 2.1. 解决方案

对于这种replaceWith无法很好的更新引用的情况，我们可以在replaceWith前后手动修复引用，但是对于`constantViolations`，我实在是不想处理了：

```javascript
function fixReference(path) {
    function _fixReference(identifierPath) {
        const binding = path.scope.getBinding(identifierPath.node.name);
        if (binding === undefined) return;
        if (binding.referencePaths.indexOf(identifierPath) !== -1) return;
        binding.referencePaths.push(identifierPath);
        binding.references = binding.referencePaths.length;
        binding.referenced = binding.references !== 0;
    }
    //traverse不会遍历自己
    if (path.node.type === "Identifier") {
        _fixReference(path);
    } else {
        path.traverse({
            Identifier(identifierPath) {
                _fixReference(identifierPath);
            }
        })
    }
}

function removeReference(path) {
    function _removeReference(identifierPath) {
        const binding = path.scope.getBinding(identifierPath.node.name);
        if (binding === undefined) return;
        const idx = binding.referencePaths.indexOf(identifierPath);
        if (idx > -1) {
            binding.referencePaths.splice(idx, 1);
            binding.references = binding.referencePaths.length;
            binding.referenced = binding.references !== 0;
        }
    }
    //traverse不会遍历自己
    if (path.node.type === "Identifier") {
        _removeReference(path);
    } else {
        path.traverse({
            Identifier(identifierPath) {
                _removeReference(identifierPath);
            }
        })
    }
}

function replaceWith(path, node) {
    removeReference(path);
    path.replaceWith(node);
    fixReference(path);
}
```

## 3. JavaScript逆向

### 3.1. 字符串编码

我们先来考虑一些简单的场景：字符串编码混淆

```javascript
//混淆前
console.log("Hello World!");
console.log("'\" \\");
//混淆后
console.log('Hello\x20World!');
console.log('\x27\x22\x20\x5c');
```

[AST树](https://astexplorer.net/#/gist/d50fb4dbdd53f36ab5a4099b7ec9e8b9/a513a53d2591276e60662e1aaaef581645a755ba)：

![](./images/01.webp)

在逆向的过程中可以使用以下Visitor反混淆：

```javascript
const stringDecodeVisitor = {
    StringLiteral(path) {
        delete path.node.extra
    }
}
```

由于根据babel文档，[StringLiteral](https://www.babeljs.cn/docs/babel-types#stringliteral)只有value属性是必须的有的，所以直接删掉extra属性就行了。

### 3.2. 无用变量

在反混淆的过程中随着代码简化，会有很多变量不再被引用，此时我们可以通过如下Vistor去除：

```javascript
const removeSymbolVisitor = {
    VariableDeclarator(path) {
        const binding = path.scope.getBinding(path.node.id.name);
        // 如标识符被修改过，则不能进行删除动作。
        if (!binding || binding.constantViolations.length > 0) {
            return;
        }
        // 未被引用
        if (!binding.referenced) {
            path.remove();
        }
    }
}
```

其中`constantViolations`可能不太好理解，举个例子，以下两行代码（即a的赋值和a的自增）均会增加`a`的`constantViolations`：

```javascript
var a = 1;
a++;
```

目前来看还有留着这种变量的需要，因为有的时候变量值不重要但是赋值操作很重要，比如如下情况：

```javascript
var a = eval(b);
```

这种情况下虽然a没有reference但是删掉a会导致`eval(b)`消失，从而导致代码逻辑错误。

### 3.3. const变量

```javascript
//混淆前
console.log(1, 1);
//混淆后
const a=1,b=a;
console.log(a,b);
```

其中只要找到type为const的[VariableDeclaration](https://www.babeljs.cn/docs/babel-types#variabledeclaration)并在其中找`init`类型为`Literal`或`Identifier`的常量，替换其中的引用即可。

Visitor如下：

```javascript
const inlineConstValueVisitor = {
    VariableDeclaration(path) {
        if (path.node.kind !== "const") return;
        // declarations: Array<VariableDeclarator> (required)
        path.get("declarations").forEach(function (path) {
            if (path.node.init === null) return;
            if (!(types.isLiteral(path.node.init) || path.node.init.type === "Identifier")) return;
            path.scope.getBinding(path.node.id.name).referencePaths.slice().forEach(function (_path) {
                replaceWith(_path, types.cloneDeepWithoutLoc(path.node.init));
            });
            removeReference(path);
            path.remove();
        });
    }
}
```

### 3.4. 多余逻辑判断

```javascript
//混淆前
console.log(1);
console.log(4);
//混淆后
if(true){
    console.log(1);
}
if(false){
    console.log(2);
}
if(false){
    console.log(3);
}else{
    console.log(4);
}
while(false){
    console.log(5);
}
```

其中[IfStatement](https://www.babeljs.cn/docs/babel-types#ifstatement)包含test、consequent、alternate三个node，alternate可以为null，我们可以根据test计算结果来替换分支逻辑。

而[WhileStatement](https://www.babeljs.cn/docs/babel-types#whilestatement)包含test和body，只有在test结果为false时才可以把整个While删去。

Visitor如下：

```javascript
const unreachablePathVisitor = {
    "IfStatement|ConditionalExpression"(path) {
        const { confident, value } = path.get("test").evaluate();
        if (confident) {
            if (value) {
                replaceWith(path, types.cloneDeepWithoutLoc(path.node.consequent));
            } else {
                if (path.node.alternate !== null) {
                    replaceWith(path, types.cloneDeepWithoutLoc(path.node.alternate));
                } else {
                    removeReference(path);
                    path.remove();
                }
            }
        }
    },
    WhileStatement(path) {
        const { confident, value } = path.get("test").evaluate();
        if (confident && value === false) {
            removeReference(path);
            path.remove();
        }
    }
}
```

### 3.5. 多余的BlockStatement块

有时候我们在替换node后有些BlockStatement块就显得多余了，比如：

```javascript
//化简前
if(true){
    console.log('Hello World!');
}
//因为IfStatement的test恒为true，所以我们可以直接用IfStatement的consequent值替换IfStatement
//化简后
{
    console.log('Hello World!');
}
```

此时[AST](https://astexplorer.net/#/gist/30890c10a021b25e758720f3d50b5d0e/a75b0e5d3fab79ef739213d8ef336a4c51e6d38d)如图：

![](./images/02.webp)

此时我们可以判断replaceWith的node是否为BlockStatement，如果是他的body数组长度是否为1，如果为1我们可以直接用他的`body[0]`去替换这个BlockStatement。

我们将上文的replaceWith改成如下形式即可达到replace的过程中自动化简BlockStatement的目的：

```javascript
function replaceWith(path, node) {
    function tryUnwarpBlockStatement(node) {
        if (node.type !== "BlockStatement" || node.body.length !== 1) return node;
        else return node.body[0];
    }
    removeReference(path);
    path.replaceWith(tryUnwarpBlockStatement(node));
    fixReference(path);
}
```

### 3.6. 表达式混淆

```javascript
//混淆前
const a = "string";
const b = false;
const b = false;
const b = true;
//混淆后
const a = "str"+"ing";
const b = "123"=="456";
const c = ![];
const d = !![];
```

对此我们可以尝试对表达式求值，如果evaluate结果为confident我们就可以用value做替换：

```javascript
const evalVisiotr = {
    "UnaryExpression|BinaryExpression|CallExpression|ConditionalExpression"(path) {
        const { confident, value } = path.evaluate();
        if (confident) {
            removeReference(path);
            path.replaceInline(types.valueToNode(value));
            path.skip();
        }
    }
}
```

### 3.7. 以数组下标方式访问成员函数

```
//混淆前
console.log('Hello World!');
//混淆后
console['log']('Hello World!');
```

[AST树](https://astexplorer.net/#/gist/d59074c774f6aa91b0f34c66f9f60664/19e4be20aad8907ab77f4fca3b36be2ae521846a)：

![](./images/03.webp)

其中访问成员函数的node为[MemberExpression](https://www.babeljs.cn/docs/babel-types#memberexpression)，其中computed变量代表是否以数组下标方式访问，property为访问的函数名称，这里将computed设置为`false`并将property设置为字符串的值来还原成员函数的访问。

反混淆用的Visitor代码：

```javascript
const callFunctionReverseVisitor = {
    CallExpression(path) {
        //callee可以为Expression | Super | V8IntrinsicIdentifier，这里只要MemberExpression
        if (path.node.callee.type === "MemberExpression") {
            const callee = path.node.callee;
            if (callee.computed === true && callee.property.type === "StringLiteral") {
                callee.computed = false
                const idxPath = path.get("callee.property")
                replaceWith(idxPath,types.identifier(callee.property.value))
            }
        }
    }
}
```

### 3.8. 替换执行函数

```javascript
//混淆后
var a = func(args);
```

此时func里面可能包含一些反反混淆代码，可能是debuger检测，也可能是代码格式化检查等。如果我们希望自己定义func并执行计算结果就可以用如下Visitor

```javascript
function functionEvalVisitor(funcName, func) {
    return {
        CallExpression(path) {
            if (path.node.callee.type === "Identifier" && path.node.callee.name === funcName) {
                removeReference(path);
                const evaluate = path.get("arguments").map((path) => { return path.evaluate() });
                if (evaluate.every((eval) => { return eval.confident })) {
                    const args = evaluate.map((eval) => { return eval.value });
                    const value = func(...args);
                    switch (typeof value) {
                        case "string":
                            path.replaceInline(types.stringLiteral(value));
                            break;
                        case "number":
                            path.replaceInline(types.numericLiteral(value));
                            break;
                        case "boolean":
                            path.replaceInline(types.booleanLiteral(value));
                            break;
                        case "undefined":
                            path.replaceInline(types.identifier('undefined'));
                            break;
                        default:
                            throw new Error("Unsupported return type");
                    }
                }
            }
        }
    }
}
```

### 3.9. 控制流平坦化

```javascript
//混淆前
function getStr(){
	return "aaaaaaaa"+func();
}
//混淆后
function getStr() {
    var a = {
        'XxitO': function (b, c) {
            return b + c;
        },
        'dXnor': 'aaaaaaaa',
        'TvVRl': function (b) {
            return b();
        }
    };
    return a['XxitO'](a['dXnor'], a['TvVRl'](func));
}
```

[AST树](https://astexplorer.net/#/gist/d39a3f16d964bc527429e857c621bc6a/c9a4074dc480a5d4569e8a44f0eac668d99c8791)：

![](./images/04.webp)

我们可以根据`MemberExpression`去找他引用的对象，然后去对象的`init.properties`找字典对应的值，然后把这个值给替换过来：

```javascript
const removeMemberExpressionVisitor = {
    MemberExpression(path) {
        if (path.node.property.type == 'StringLiteral') {
            const binding = path.scope.getBinding(path.node.object.name)
            if (binding !== undefined) {
                const objPath = binding.path
                if (objPath.node.init !== undefined && objPath.node.init.type === 'ObjectExpression') {
                    const objPropertiesPath = objPath.get("init.properties")
                    const propertyPath = objPropertiesPath.find((_path) => { return _path.node.type === 'ObjectProperty' && _path.node.key.type === 'StringLiteral' && _path.node.key.value === path.node.property.value })
                    if (propertyPath === undefined) return;
                    const node = propertyPath.node;
                    const value = node.value;
                    // 复制Node需要深拷贝
                    if (types.isLiteral(value)) {
                        //Literal不包含引用
                        replaceWith(path, types.cloneDeepWithoutLoc(node.value))
                    } else if (value.type === 'FunctionExpression') {
                        //仅处理没有引用的FunctionExpression
                        if (value.id === null && value.generator === false && value.async === false && hasSingleStatement(value) && isRecursionFunction(propertyPath.get('value')) === false) {
                            replaceWith(path, types.cloneDeepWithoutLoc(node.value));
                        }
                    } else {
                        return;
                    }
                }
            }
        }
    }
}
```

运行后效果如下:

```javascript
function getStr() {
  var a = {
    "XxitO": function (b, c) {
      return b + c;
    },
    "dXnor": "aaaaaaaa",
    "TvVRl": function (b) {
      return b();
    }
  };
  return function (b, c) {
    return b + c;
  }("aaaaaaaa", function (b) {
    return b();
  }(func));
}
```

首先不得不承认它更丑了，但你就说控制流平坦化解没解决吧(大雾)，上面的`var a`可以用`removeSymbolVisitor`去除，而下面的`FunctionExpression`我们后续再处理。

### 3.10. 函数调用混淆

```javascript
//混淆前
func(0x400 - 233, 0x200);
func(123, 456);
console.log(1 - 2 - 3, [4, 5, 6, 7]);
console.log(1 - 2 - 999, []);
console.log(3 - 4 - 3, []);
//混淆后
function a(a, b, c, d, e, f) {
  return func(d - 233, b);
}
a(0x100, 0x200, 0x300, 0x400, 0x500, 0x600);

(function (a, b) {
  return func(a, b);
})(123, 456);

function b(a, b, c = 3, ...d) {
  return console.log(a - b - c, d);
}
b(1, 2, undefined, 4, 5, 6, 7);
b(1, 2, 999);
b(3, 4);
```

这两种情况我们分开考虑，对于`FunctionDeclaration`我们只要将函数`a`给内联即可，随后他会变成第二种`FunctionExpression`的状态，首先我们要确定我们可以inline的代码，对于复杂的函数我们不动：

```javascript
function hasSingleStatement(funcNode) {
    return funcNode.body.type === 'BlockStatement' && funcNode.body.body.length === 1 && funcNode.body.body[0].type === "ReturnStatement";
}
```

这个代码会判断一个函数是否只有一个return代码块，只有满足条件才会返回true。

其次这个函数还不能递归，递归内联的话就寄了：

```javascript
function isRecursionFunction(funcPath) {
    // 他如果还能通过别的方式递归那我也没法了
    if (funcPath.node.id === null) return false;
    let ret = false;
    funcPath.traverse({
        enter(path) {
            if (funcPath.parentPath.scope.bindings[funcPath.node.id.name].referencePaths.some(function (refPath) { return refPath.node === path.node; })) {
                ret = true;
                path.stop();
            }
        }
    })
    return ret;
}
```

然后我们遍历`FunctionDeclaration`，将所有满足调教的函数从`FunctionDeclaration`内联成`FunctionExpression`，这个过程要仔细处理变量引用，相当的麻烦：

```javascript
function inlineNamedFunction(path) {
    // 没考虑通过arguments访问参数的情况
    const node = path.node
    if (!hasSingleStatement(node)) return;
    if (node.generator || node.async) return;
    if (isRecursionFunction(path)) return;
    if (node.id !== null) {
        const name = node.id.name;
        const binding = path.scope.parent.bindings[name];
        _referencePaths = []
        binding.referencePaths.slice().forEach(function (nodePath) {
            if (nodePath.parent.type === "CallExpression") {
                _node = types.cloneDeepWithoutLoc(node);
                nodePath.replaceWith(types.functionExpression(null, _node.params, _node.body, _node.generator, _node.async));
                inlineFunction(nodePath, nodePath.parentPath);
            } else {
                _referencePaths.push(nodePath);
            }
        });
        binding.referencePaths = _referencePaths;
        binding.references = _referencePaths.length;
        binding.referenced = binding.references !== 0;
    }
}
const inlineFunctionDeclarationVisitor = {
    FunctionDeclaration(path) {
        if (path.node.id) inlineNamedFunction(path);
        if (!(path.node.id && path.scope.parent.bindings[path.node.id.name].referenced)) {
            removeReference(path);
            path.remove();
        }
    }
}
```

这时候我们再来处理`FunctionExpression`，我们遍历所有`CallExpression`，检查调用的目标是否为`FunctionExpression`，这个`FunctionExpression`也有`id`属性，因此`FunctionDeclaration`该做的检查他是一点都不能少啊：

```javascript
const inlineFunctionExpressionVisitor = {
    CallExpression(path) {
        if (path.node.callee.type === 'FunctionExpression' && hasSingleStatement(path.node.callee)) {
            if (path.node.callee.id !== null) inlineNamedFunction(path.get("callee"));
            inlineFunction(path.get("callee"), path);
        }
    }
}
```

然后我们实现具体的内联功能，其中`functionExpression`的`params`真的是多种多样，而引用一处理不好也会寄，总之直接看代码吧：

```javascript
function inlineFunction(func, call) {
    const arg = call.node.arguments;
    // functionExpression
    // params: Array<Identifier | Pattern | RestElement> (required)
    func.node.params.forEach(function (param, idx) {
        let paramName;
        if (types.isIdentifier(param)) {
            paramName = param.name;
        } else if (types.isPattern(param)) {
            if (param.left.type !== "Identifier") throw new Error('unknown node type');
            paramName = param.left.name;
        } else if (types.isRestElement(param)) {
            if (param.argument.type !== "Identifier") throw new Error('unknown node type');
            paramName = param.argument.name;
        }
        func.scope.bindings[paramName].referencePaths.slice().forEach(function (path) {
            if (path.node.type === "Identifier") {
                // node未修改完 replace的时候没有正确的scope 因此需要在最后修复reference
                if (types.isIdentifier(param)) {
                    removeReference(path);
                    path.replaceWith((arg[idx] === undefined ? types.identifier("undefined") : types.cloneDeepWithoutLoc(arg[idx])));
                } else if (types.isPattern(param)) {
                    removeReference(path);
                    path.replaceWith(types.cloneDeepWithoutLoc((arg[idx] === undefined || arg[idx].value === undefined) ? param.right : arg[idx]));
                } else if (types.isRestElement(param)) {
                    removeReference(path);
                    path.replaceWith(types.arrayExpression(arg.slice(idx)));
                }
            } else {
                throw new Error('unknown node type');
            }
        })
    })
    replaceWith(call, types.cloneDeepWithoutLoc(func.node.body.body[0].argument));
}
```

### 3.11. 使用switch的控制流平坦化

```javascript
//混淆前
console.log("0");
console.log("1");
console.log("2");
console.log("3");
console.log("4");
console.log("5");
//混淆后
var aaaaaa = ["2", "0", "3", "4", "1", "5"];
var bbbbbb = 0x0;
while (true) {
  switch (aaaaaa[bbbbbb++]) {
    case "0":
      console.log("1");
      continue;
    case "1":
      console.log("4");
      continue;
    case "2":
      console.log("0");
      continue;
    case "3":
      console.log("2");
      continue;
    case "4":
      console.log("3");
      continue;
    case "5":
      console.log("5");
      continue;
  }
  break;
}
```

这里我们找到控制执行流程的数组，然后按照数组顺序还原代码即可：

```javascript
const switchControlsFlowFlatteningVisitor = {
    WhileStatement(path) {
        const { confident: whileConfident, value: whileValue } = path.get("test").evaluate();
        if (!(whileConfident === true && whileValue === true)) return;
        if (!(path.node.body.type === "BlockStatement")) return;
        const whileBodyNode = path.node.body;
        if (!(whileBodyNode.body.length === 2 && whileBodyNode.body[0].type === "SwitchStatement" && whileBodyNode.body[1].type === "BreakStatement")) return;
        const switchBodyNode = whileBodyNode.body[0];
        if (!(switchBodyNode.discriminant.type === "MemberExpression" && switchBodyNode.discriminant.object.type === "Identifier")) return;
        const listBinding = path.scope.getBinding(switchBodyNode.discriminant.object.name)
        if (listBinding === undefined) return;
        if (!(listBinding.path.node.type === "VariableDeclarator" && listBinding.path.node.init !== null)) return;
        const { confident: listConfident, value: listValue } = listBinding.path.get("init").evaluate();
        if (!(listConfident === true && Array.isArray(listValue))) return;
        const consequent = Object.fromEntries(switchBodyNode.cases.map(x => [x.test.value, x.consequent]));
        newCode = listValue.map(x => consequent[x]);
        if (newCode.some((x) => x === undefined)) return;
        if (newCode.some((x) => x.at(-1).type !== "ContinueStatement")) return;
        newCode = newCode.map((x) => x.slice(0, -1));
        newCode = newCode.flat();
        newCode = newCode.map((x) => types.cloneDeepWithoutLoc(x));
        newCodeStatement = types.blockStatement(newCode);
        replaceWith(path, newCodeStatement);
    }
}
```

## 4. 后记

文章里出现的visitor可以在[visitor.js](https://gist.github.com/jht3QAQ/260ed36802659209b1c27a411c692833)中找到，代码未经过严格测试，可能包含一些bug(至少已知不会处理path的constantViolations值，并且在内联函数的过程中不会处理通过arguements访问的参数)，但是日常使用应该问题不大，总之babel很强大，但是bug少点就好了(悲)。
