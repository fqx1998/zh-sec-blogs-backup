---
title: NumenCTF
author: sh1k4ku
blog_name: sh1k4ku's blog
blog_url: https://sh1k4ku.github.io/
source_url: https://sh1k4ku.github.io/numenctf
published_at: '2023-04-04'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- blockchain
summary: 合约审计比赛
license: 版权归原作者所有
content_hash: sha256:9458fe33e355be3bf61737396f7892fc27e267124e087c98a9b6bb590fe19d3e
---

> **原文标题**：NumenCTF
> **作者 / 博客**：sh1k4ku（[sh1k4ku's blog](https://sh1k4ku.github.io/)）
> **原文链接**：<https://sh1k4ku.github.io/numenctf>
> **发布日期**：2023-04-04 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

合约审计比赛

# wp

[NUMEN CTF writeup
by ChaMd5 | CN-SEC 中文网](https://cn-sec.com/archives/1645084.html)

[DeFiHackLabs’s Substack
| SunWeb3Sec | Substack](https://defihacklabs.substack.com/)

# SimpleCall

```
pragma solidity ^0.7.0;

contract ExistingStock {

	address public owner;
    address private reserve;

	string public name = "Existing Stock";
	string public symbol = "ES";
	uint256 public decimals = 18;
	uint256 public totalSupply = 200000000000;
    uint8 public frequency = 1;

	bool public Lock = false;
	bool public result;
	bool public flag;

	event Approval(address indexed from, address indexed to, uint number);
	event Transfer(address indexed from, address indexed to, uint number);
	event Deposit(address indexed to, uint number);
	event Withdraw(address indexed from, uint number);
    event Target(address indexed from, bool result);

	mapping (address => uint) public balanceOf;
	mapping (address => mapping (address => uint)) public allowance;

	constructor() public {
	    owner = msg.sender;
	    balanceOf[owner] = totalSupply;
	}

	function approve(address to, uint number) public returns (bool) {
	    allowance[msg.sender][to] = number;
	    emit Approval(msg.sender, to, number);
	    return true;
	}

	function transfer(address _to, uint _value) public returns (bool) {
	    require(balanceOf[msg.sender] - _value >= 0);
	    balanceOf[msg.sender] -= _value;
	    balanceOf[_to] += _value;
	    return true;
	}

	function transferFrom(address from, address to, uint number) public returns (bool){

        require(balanceOf[from] >= number);

	    if (from != msg.sender && allowance[from][msg.sender] != uint256(-1)) {
	        require(allowance[from][msg.sender] >= number);
	        allowance[from][msg.sender] -= number;
	    }

	    balanceOf[from] -= number;
	    balanceOf[to] += number;

	    emit Transfer(from, to, number);
	    return true;
	}

	function privilegedborrowing(uint256 value,address secure,address target,bytes memory data) public {
        require(Lock == false && value >= 0 && value <= 1000);
	    balanceOf[address(this)] -= value;
	    balanceOf[target] += value;

	    address(target).call(data);

	    Lock = true;

	    require(balanceOf[target] >= value);
	    balanceOf[address(this)] += value;
	    balanceOf[target] -= value;

	    Lock = false;
	}

    function withdraw(uint number) public {
	    require(balanceOf[msg.sender] >= number);
	    balanceOf[msg.sender] -= number;
	    (msg.sender).transfer(number);
	    emit Withdraw(msg.sender, number);
	}

	function setflag() public {
	    if(balanceOf[msg.sender] > 200000 && allowance[address(this)][msg.sender] > 200000){
			flag = true;
		}
	}

	function isSolved() public view returns(bool){
	    return flag;
    }

}
```

要满足的是：

![image-20220828145823279](./images/01.webp)

balanceOf会下溢，利用transfer函数可以满足第一个条件：

![image-20230416230045087](./images/02.webp)

只有approve能修改allowance，但是发起方只能是msg.sender

![image-20230404105532045](./images/03.webp)

privilegeborrowing存在任意地址的call调用，调用后会使得msg.sender改为target，所以可以满足第二个条件

![image-20230404105113104](./images/04.webp)

![image-20230330182715865](./images/05.webp)

![img](./images/06.webp)

# counter

```
pragma solidity ^0.8.13;

contract Deployer {
    constructor(bytes memory code) {
        assembly { return (add(code, 0x20), mload(code)) }
        }
}
contract SmartCounter{
    address public owner;
    address public target;
    bool flag=false;
    constructor(address owner_){
        owner=owner_;
    }
    function create(bytes memory code) public{
        require(code.length<=24);
        target=address(new Deployer(code));
    }

    function A_delegateccall(bytes memory data) public{
        (bool success,bytes memory returnData)=target.delegatecall(data);
        require(owner==msg.sender);
        flag=true;
    }
    function isSolved() public view returns(bool){
        return flag;
    }
}
```

先学一下solidity的内存布局[Solidity - 内存布局 - 简书
(jianshu.com)](https://www.jianshu.com/p/f01a5790e8cb)

delegatecall调用的时候我们的地址会变成tx.origin，又由于owner在slot0，所以把tx.origin存到slot0即可满足owner=msg.sender。构造的code为：

```
ORIGIN
PUSH1 0x00
SSTORE

32600055
```
