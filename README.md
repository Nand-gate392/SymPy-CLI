# SymPy-CLI
一个不~~断~~完善的SymPy的命令行工具（~~其实就是滚木~~）

## 安装方法
```
git clone https://github.com/Nand-gate392/SymPy-CLI
```

## 命令
创建符号：
```
>>>symb x,y,z
symbol x, y, z are created.
```
解方程：
```
>>>solve 2*x=1 x
{1/2}
>>>solve y=x**2+1 x
{-sqrt(y - 1), sqrt(y - 1)}
```
创建矩阵：
```
>>>mtrx A 2,3
matrix A is created.
>>>print(A)
Matrix([[0, 0, 0], [0, 0, 0]])
```
退出：
```
>>>quit
```

## 预计更新
- 矩阵相关操作
- 微积分
