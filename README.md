# QWeShare

QWeShare 是一个示例性的可分发 Python 包，采用现代 `pyproject.toml` 配置与 `src` 布局，方便安装与维护。

## 安装

```bash
pip install QWeShare
```

或在本地源码中开发安装：

```bash
pip install -e .
```

## 使用

- 作为库：

```python
from qweshare import share
print(share("你好世界", target="friends"))
```

- 作为命令行：

```bash
qweshare "你好世界" -t friends
```

## 兼容性
- 需要 Python 3.8 及以上版本。

## 开发
- 源码位于 `src/qweshare/`
- 版本号位于 `qweshare/__init__.py` 的 `__version__`

## 发布（示例）
可参考 PyPI 发布流程：
1. 生成发行包：
   ```bash
   python -m build
   ```
2. 上传到 PyPI（需要配置凭据）：
   ```bash
   twine upload dist/*
   ```