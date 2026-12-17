# vibe-demo

学 Python 的练习仓库，四个小工具。

| 目录 | 是什么 |
|---|---|
| `calc/` | 加减法计算器 |
| `wc/` | 统计文本文件的行数 / 词数 / 字符数 |
| `price/` | 电商保本价计算（单个 + 批量） |
| `sell/` | 商品卖点生成（调用 DeepSeek） |

## 跑测试

```cmd
cd /d D:\vibe-demo
python -m pytest -q
```

## 跑工具

```cmd
cd price
python price.py 30 5 0.05 0.15 8
python batch.py
```

```cmd
cd sell
python gen_ads.py
```
