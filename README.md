# jd-xiot-core-python

JD XIoT core library for Python 3.10+.

- PyPI 发行名: `jd-xiot-core`
- 安装: `pip install jd-xiot-core`
- 导入名: `import jd_xiot_core`

## install lib for test
```bash
pip install -e .
```

## run test
```bash
python test.py
```

## publish

发布由 GitHub Actions + PyPI Trusted Publishing 自动完成，无需本地 `twine`：

1. 修改 `pyproject.toml` 里的 `version`（例如 `0.0.16`）。
2. 提交并推送到 `master`，CI 会自动构建并跑测试。
3. 打与版本号一致的 tag 并推送：
   ```bash
   git tag v0.0.16
   git push origin v0.0.16
   ```

推送 tag 会触发 `.github/workflows/release.yml`：校验 tag 与 `pyproject.toml` 版本一致 → 构建 sdist/wheel → 通过 Trusted Publishing 发布到 PyPI。

CI 配置见 `.github/workflows/ci.yml`（push/PR 构建 + 测试）。
