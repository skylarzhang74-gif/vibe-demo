# AGENTS.md

这个仓库是我学 Python 的练习场，里面有 4 个小工具。
给 AI 看：改代码前先读这个文件。

## 目录

- `calc/`  加减法计算器
- `wc/`    统计文本文件的行数、词数、字符数
- `price/` 电商保本价计算（`price.py` 单个、`batch.py` 批量）
- `sell/`  商品卖点生成（拼 prompt、调 DeepSeek、切结果）

## 怎么跑

```cmd
cd /d D:\vibe-demo
python -m pytest -q                # 跑全部测试，期望全绿

cd price
python price.py 30 5 0.05 0.15 8   # 单个商品保本价
python batch.py                     # 批量（读 products.csv）

cd ..\sell
python gen_ads.py                   # 生成卖点（需要环境变量 DEEPSEEK_API_KEY）
```

## 约定

- 新功能写成独立函数，不要塞进 `if __name__ == "__main__":`
- 测试文件 `test_*.py`，函数名 `test_*`
- 每个新函数至少 1 个测试
- 读文件必须写 `encoding="utf-8"`

## 禁区

- 不许修改已有测试的断言
- 不许提交 API key / 密钥
- 不许 `git push --force`、`rm -rf`
- 新增依赖要先跟我说

## 什么算完成

1. `python -m pytest -q` 全绿
2. 真跑一次命令，看到输出
3. `git add -A` + `git commit`

## 已知的坑

- `batch.py` 要先 `cd price` 再跑，否则找不到 `products.csv`
- `def` 别打成 `dev`
- 函数名别被变量名覆盖：写 `ads = parse_ads(text)`，不是 `parse_ads = parse_ads(text)`
