# copilot

给一个函数名，找出它在哪些文件、哪一行出现过。

## 怎么跑

cd copilot
python find_usage.py count_lines ..

## 评测

python eval.py → 当前 8/8 = 100%

## 试过但失败的方法

- grep 只能匹配文本，连注释、字符串里的名字都算（sample.py 就是例子）
- 要区分「定义 / 调用」，需要 AST 解析