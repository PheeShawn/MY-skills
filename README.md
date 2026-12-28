# MY-skills

每个技能独立存放于 `skills/<skill-name>/`，目录名与 `SKILL.md` 中的 `name` 一致。参考资料、脚本、模板和测试放在各自的技能目录内。

| 技能 | 用途 |
| --- | --- |
| [job-search-assistant](skills/job-search-assistant/SKILL.md) | 招聘核查、雇主尽调、投递建议、Excel 账本与简历定制 |

本仓库只保存技能源码和可版本化的参考资料。实际简历、个人配置、岗位账本和运行数据请放在独立工作目录，不要提交。

## 本地验证求职助手

需 Python 3.10+；账本发布脚本使用 `fcntl`，支持 macOS / Linux。

```sh
python3 -m pip install -r skills/job-search-assistant/requirements.txt
python3 -B -m unittest discover -s skills/job-search-assistant/tests -v
python3 skills/job-search-assistant/scripts/validate_report.py skills/job-search-assistant/assets/report-template.html --template
```

开发验证使用示例数据，不需要实际简历或访问招聘网站。
