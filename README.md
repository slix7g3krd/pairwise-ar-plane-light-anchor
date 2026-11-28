# pairwise-ar-plane-light-anchor

## 领域

游戏、图形与多媒体

## 主题

AR 平面检测与光照估计锚定

## 说明

位姿时间对齐、光照探针更新、平面归属仲裁。

初始状态下 `graphics/ar_anchor.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
