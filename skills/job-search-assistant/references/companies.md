# 公司清单
这是唯一公司清单。扫描读取「有中国区社招」「只有全球站」「只有候选入口」三段，一段一家招聘站。字段名保持不变。补上招聘站后，把公司从后面的表移到对应段落。
「暂无招聘站」不进官网扫描。猎聘按城市和宽词扫，不按这些名字逐家查。「移出扫描的名称」扫描不读。渠道不计官网覆盖。
有中国区社招 53 家，只有全球站 28 家，只有候选入口 53 家，暂无招聘站 90 家，移出扫描 261 家，渠道 3 家。

## 有中国区社招

### 拜耳 `C0003`
- 相关主体：拜耳影像诊断；拜耳（中国）有限公司
- 中国区：https://app.mokahr.com/social-recruitment/bayer/148387
- 全球：https://jobs.bayer.com/
- 公司主页：https://www.bayer.com.cn/
- 猎聘公司页：https://www.liepin.com/company-jobs/8531367/
- 不扫与筛选：中国区 Moka 社招；另有全球 jobs.bayer.com；有历史入口与其他单位共用
- 备注：官网：集团共用入口线索；需按本业务线筛选；官网：基线可信域/租户路径；列表待查
- 别名：拜耳（中国）有限公司；Bayer 拜耳；拜耳(中国)有限公司；拜耳
- 原编号：U0007；U0008
- 来源：医疗相关；companies_md_foreign；JD基线
- 来源编号：医疗相关:140；医疗相关:293；scope-180.csv:10；在招全表:44；在招全表:45；在招全表:46；在招全表:101；在招全表:132；待审附录:17
- 来源公司编号：4119；12695
- 官网状态：有已核实入口
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：Bayer

```json
[
  {
    "url": "https://jobs.bayer.com/",
    "bucket": "official_global_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "跳转后标题为“拜耳招聘”，页脚为 Bayer AG。可见 Senior Medical Director 等职位行和美国、巴西等地工作地点；国家/地区筛选含 China。属全球列表，未确认拜耳中国法人或影像诊断专属职位。"
  },
  {
    "url": "https://www.liepin.com/company-jobs/8531367/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0007"
  },
  {
    "url": "https://app.mokahr.com/social-recruitment/bayer/148387",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题为“拜耳中国 - 社会招聘”，中国区品牌可见；正文仅品牌与 Moka，未见影像诊断部门、法人全称、搜索导航或职位行。"
  },
  {
    "url": "https://www.bayer.com.cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  }
]
```

### 默沙东 `C0004`
- 相关主体：默沙东（MSD）｜默沙东（中国）投资有限公司
- 中国区：https://www.ajinga.com/msdchina/professionals
- 公司主页：https://www.merck.com/
- 单岗：https://www.ajinga.com/job-detail-new/223462/c/
- 猎聘公司页：https://www.liepin.com/company-jobs/8221676/
- 不扫与筛选：Ajinga；不扫 campus.51job.com/msd
- 备注：官网：第三方ATS单岗线索；无已核实列表
- 别名：默沙东（中国）投资有限公司；MSD 默沙东；默沙东
- 原编号：U0009
- 来源：医疗相关；companies_md_foreign；JD基线
- 来源编号：医疗相关:147；scope-180.csv:9；在招全表:19
- 来源公司编号：4074
- 官网状态：有已核实入口
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：MSD

```json
[
  {
    "url": "https://www.ajinga.com/job-detail-new/223462/c/",
    "bucket": "official_job_urls",
    "status": "历史页面可读·待核",
    "observed_on": "2026-12-23",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0009"
  },
  {
    "url": "https://www.ajinga.com/msdchina/professionals",
    "bucket": "official_cn_urls",
    "status": "可见职位列表",
    "source": "Edge 窗口直访",
    "note": "Edge 窗口标题为「默沙东社会招聘」。页面写出共有 215 个职位，可见 Manager, Clinical Research（上海市）和 Assoc. Dir., Clinical Supply Project Manager（北京市）。",
    "observed_on": "2026-12-29"
  },
  {
    "url": "https://www.merck.com/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company-jobs/8221676/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0009"
  },
  {
    "url": "https://jobs.msd.com/cn/zh",
    "status": "非招聘入口",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认中国大陆职位在 Ajinga 社招页，不在 jobs.msd.com/cn/zh。"
  }
]
```

### 西门子医疗 `C0006`
- 相关主体：西门子医疗系统有限公司
- 中国区：https://jobs.siemens.com.cn/healthineers/
- 备注：官网：基线可信域/租户路径；列表待查
- 别名：Siemens Healthineers 西门子医疗；西门子医疗 Siemens Healthineers；西门子医疗
- 原编号：U0011
- 来源：医疗相关；approved_27；JD基线
- 来源编号：医疗相关:149；scope-180.csv:143；在招全表:156
- 来源公司编号：1716
- 官网状态：有候选入口·待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://jobs.siemens.com.cn/healthineers/",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 200，未返回可读标题或正文。仅凭域名和 healthineers 路径无法确认西门子医疗招聘主体、中国区范围、导航或职位。"
  }
]
```

### 罗氏 `C0007`
- 相关主体：罗氏制药｜上海罗氏制药有限公司；罗氏诊断｜罗氏诊断 Roche Diagnostics
- 中国区：https://careers.roche.com/cn/zh
- 全球：https://roche.wd3.myworkdayjobs.com/en-US/roche-ext
- 公司主页：https://www.roche.com.cn/
- 猎聘公司页：https://www.liepin.com/company-jobs/916012/
- 不扫与筛选：有历史入口与其他单位共用
- 备注：官网：基线可信域/租户路径；列表待查
- 别名：上海罗氏制药有限公司；Roche 罗氏制药；Roche 罗氏；罗氏
- 原编号：U0012；U0023
- 来源：医疗相关；companies_md_foreign；JD基线
- 来源编号：医疗相关:152；医疗相关:216；scope-180.csv:5；在招全表:7；在招全表:23；在招全表:25；在招全表:30；已确认下架:21；已确认下架:38；已确认下架:48；在招全表:11
- 来源公司编号：1709；29103
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：Roche

```json
[
  {
    "url": "https://www.roche.com.cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company-jobs/916012/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0012"
  },
  {
    "url": "https://roche.wd3.myworkdayjobs.com/en-US/roche-ext",
    "bucket": "official_global_urls",
    "status": "本次访问受限",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 429，返回 Security Check，要求启用 JavaScript 和 Cookie 才能继续。未核实罗氏制药、罗氏诊断的职位或地区覆盖。"
  },
  {
    "url": "https://careers.roche.com/cn/zh",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "罗氏中国招聘页，标题为「罗氏招聘 - 探索更多职业机会」，有搜索结果区和「加入罗氏」。本次摘录未见具体职位行。"
  }
]
```

### 赛诺菲 `C0008`
- 相关主体：赛诺菲疫苗；赛诺菲（中国）投资有限公司
- 中国区：https://jobs.sanofi.cn/zh-hans/%E6%B1%82%E8%81%8C
- 全球：https://jobs.sanofi.com/en/search-jobs
- 不扫与筛选：有历史入口与其他单位共用
- 别名：赛诺菲（中国）投资有限公司；SANOFI 赛诺菲；赛诺菲 Sanofi
- 原编号：U0013；U0014
- 来源：医疗相关；image_added_11
- 来源编号：医疗相关:154；scope-180.csv:171
- 来源公司编号：4083
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://jobs.sanofi.cn/zh-hans/%E6%B1%82%E8%81%8C",
    "bucket": "official_cn_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "赛诺菲中国职位搜索。页面写出 975 个职位，可见 Medical Information 相关岗位（上海，中国）和糖尿病事业部地区经理（地点写成都，中国），同时有印度、马来西亚等海外职位。未单列赛诺菲疫苗或赛诺菲（中国）投资有限公司。两家主体共用此入口。"
  },
  {
    "url": "https://jobs.sanofi.com/en/search-jobs",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "Sanofi 全球职位搜索页，标题为 Search Jobs。本次未见中国职位行。"
  }
]
```

### 联影智能 `C0011`
- 相关主体：联影智能｜上海联影智能科技股份有限公司
- 中国区：https://www.uii-ai.com/socialrecruitment/
- 猎聘公司页：https://www.liepin.com/company/9761547/
- 不扫与筛选：官网可见社招列表和分页控件；未跑完分页；官网仍链接至此，但公开访问重定向至错误页；不当作列表扫描
- 别名：上海联影智能科技股份有限公司；联影智能
- 原编号：U0022
- 来源：医疗相关；companies_md_domestic；JD基线
- 来源编号：医疗相关:184；scope-180.csv:39；在招全表:120
- 来源公司编号：36488
- 官网状态：有已核实入口
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：医学影像 AI（UII）

```json
[
  {
    "url": "https://www.uii-ai.com/socialrecruitment/",
    "bucket": "official_cn_urls",
    "status": "入口已核实",
    "observed_on": "2026-12-23",
    "source": "直接复核公开招聘页"
  },
  {
    "url": "https://www.liepin.com/company/9761547/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0022"
  },
  {
    "url": "https://uii-ai.zhiye.com/social/jobs",
    "status": "入口失效",
    "observed_on": "2026-12-23",
    "source": "直接复核公开招聘页"
  }
]
```

### 雅培 `C0013`
- 相关主体：雅培（中国）有限公司；雅培医疗器械贸易（上海）有限公司
- 中国区：https://ideal.51job.com/abbott/sc/job_list.html
- 全球：https://www.jobs.abbott/global/zh
- 公司主页：https://www.abbott-vascular.cn/
- 猎聘公司页：https://www.liepin.com/company/9904551/
- 不扫与筛选：有历史入口与其他单位共用
- 别名：雅培；Abbott 雅培；雅培医疗器械贸易（上海）有限公司
- 原编号：U0036；U0127
- 来源：医疗相关；companies_md_foreign
- 来源编号：医疗相关:13；医疗相关:105；scope-180.csv:7
- 来源公司编号：42700；17946
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：Abbott

```json
[
  {
    "url": "https://ideal.51job.com/abbott/sc/job_list.html",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "雅培中国招聘平台。页面有职位筛选和职位搜索，正文主要是雅培中国公司介绍，本次未见职位行。未单列雅培（中国）有限公司或雅培医疗器械贸易（上海）有限公司。"
  },
  {
    "url": "https://www.jobs.abbott/global/zh",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "雅培中文全球招聘首页，标题为雅培公司招贤纳士，有搜索职位入口。搜索结果页是未替换模板，不能据此判定无职位。"
  },
  {
    "url": "https://www.abbott-vascular.cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company/9904551/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0127"
  }
]
```

### 灵北制药 `C0018`
- 相关主体：灵北制药（中国）有限公司
- 中国区：https://www.lundbeck.com/cn/cn/careers/job-opportunities/vacancies
- 候选入口：https://www.lundbeck.com/global/careers
- 别名：灵北制药；灵北 Lundbeck
- 原编号：U0064
- 来源：医疗相关；image_added_11
- 来源编号：医疗相关:41；scope-180.csv:178
- 来源公司编号：39350
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.lundbeck.com/global/careers",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "灵北全球职业页，标题为 Careers。摘录正文主要是疾病与治疗领域导航，本次未见职位行或中国职位。"
  },
  {
    "url": "https://www.lundbeck.com/cn/cn/careers/job-opportunities/vacancies",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "灵北中国「工作机会」页。本次正文主要是网站导航，未见职位行。与已有全球职业页并存。"
  }
]
```

### 吉利德 `C0019`
- 相关主体：吉利德（上海）医药科技有限公司；吉利德科学（中国）有限公司
- 中国区：https://gilead.yello.co/job_boards/v42vD4vKxb3AkKvV93YsrQ；https://gilead.wd1.myworkdayjobs.com/zh-CN/gileadcareers
- 不扫与筛选：有历史入口与其他单位共用
- 备注：待核：同简称：吉利德；多主体：吉利德
- 别名：吉利德；吉利德 Gilead Sciences
- 原编号：U0067；U0135
- 来源：医疗相关；image_added_11
- 来源编号：医疗相关:44；scope-180.csv:179；医疗相关:113
- 来源公司编号：38866；17725
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://gilead.wd1.myworkdayjobs.com/gileadcareers",
    "status": "非招聘入口",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户改为中文 Workday：https://gilead.wd1.myworkdayjobs.com/zh-CN/gileadcareers"
  },
  {
    "url": "https://gilead.yello.co/job_boards/v42vD4vKxb3AkKvV93YsrQ",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认用此职位板替代打不开的 gilead.com.cn。"
  },
  {
    "url": "https://gilead.wd1.myworkdayjobs.com/zh-CN/gileadcareers",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认吉利德中文 Workday 可用。英文路径本次正文为空。"
  }
]
```

### 礼来 `C0028`
- 相关主体：礼来公司；礼来（上海）管理有限公司；礼来苏州制药有限公司；礼来(中国)研发有限公司
- 中国区：https://careers.lilly.com/global/zh/china
- 全球：https://lilly.wd115.myworkdayjobs.com/LLY；https://careers.lilly.com/us/en
- 公司主页：https://www.lilly.com.cn/index.html#/
- 猎聘公司页：https://www.liepin.com/company-jobs/8716798/
- 不扫与筛选：有历史入口与其他单位共用
- 备注：官网：基线可信域/租户路径；列表待查
- 别名：礼来；礼来中国；礼来（中国）研发有限公司；Lilly礼来
- 原编号：U0105；U0212；U0257；U0271
- 来源：医疗相关；companies_md_foreign；JD基线
- 来源编号：医疗相关:83；医疗相关:203；医疗相关:256；医疗相关:275；医疗相关:349；scope-180.csv:15；已确认下架:10；已确认下架:11
- 来源公司编号：37916；32414；18139；15262；4131
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：Lilly

```json
[
  {
    "url": "https://lilly.wd115.myworkdayjobs.com/en-US/LLY",
    "status": "非招聘入口",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户改为礼来中国职位页 https://careers.lilly.com/global/zh/china 。此 Workday 英文路径正文为空。"
  },
  {
    "url": "https://lilly.wd115.myworkdayjobs.com/LLY",
    "bucket": "official_global_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 200，页面描述提及 Lilly，HTML 无正文。未见招聘导航或职位行，无法确认礼来（中国）研发有限公司或招聘地区。"
  },
  {
    "url": "https://lilly.wd115.myworkdayjobs.com/en-US/LLY",
    "status": "非招聘入口",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户改为礼来中国职位页 https://careers.lilly.com/global/zh/china 。此 Workday 英文路径正文为空。"
  },
  {
    "url": "https://www.lilly.com.cn/index.html#/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company-jobs/8716798/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0271"
  },
  {
    "url": "https://careers.lilly.com/us/en",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "Edge 窗口直访",
    "note": "Edge 打开 careers.lilly.com/cn/zh 后跳到美国英文页，标题为 Find Your Career with Eli Lilly。本次未见中国职位行。与已有 Workday 并存。"
  },
  {
    "url": "https://careers.lilly.com/global/zh/china",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认礼来中国职位页。careers.lilly.com/cn/zh 会跳到美国站。"
  }
]
```

### 阿斯利康 `C0034`
- 相关主体：阿斯利康投资（中国）有限公司；阿斯利康制药有限公司；阿斯利康药业（中国）有限公司；阿斯利康／Evinova
- 中国区：https://job-search.astrazeneca.cn/
- 全球：https://careers.astrazeneca.com/
- 不扫与筛选：有历史入口与其他单位共用
- 备注：待核：多主体：阿斯利康；官网：基线可信域/租户路径；列表待查
- 别名：AstraZeneca 阿斯利康；阿斯利康；阿斯利康 AstraZeneca；阿斯利康（AstraZeneca）；AZN阿斯利康
- 原编号：U0121；U0232；U0233；U0517
- 来源：医疗相关；image_added_11；JD基线
- 来源编号：医疗相关:99；医疗相关:225；scope-180.csv:170；在招全表:157；在招全表:158；在招全表:159；在招全表:160；在招全表:167；本轮待核:3；本轮待核:4；本轮待核:5；本轮待核:6；医疗相关:233；医疗相关:330；在招全表:161；本轮待核:7
- 来源公司编号：25235；28484；27706；5187
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://job-search.astrazeneca.cn/",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "阿斯利康中文招聘入口，可见‘搜索职位’、关键词和地点字段及‘查看我们提供的所有机会’，并链接中国区隐私声明与全球站；本页未见职位行，未核实是否仅限中国或涵盖 Evinova。"
  },
  {
    "url": "https://job-search.astrazeneca.cn/",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "阿斯利康中文招聘入口，可见搜索职位、关键词和地点字段。本页未见职位行，未单列阿斯利康制药有限公司或阿斯利康药业（中国）有限公司。与 U0121、U0517 共用。"
  },
  {
    "url": "https://job-search.astrazeneca.cn/",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "阿斯利康中文招聘入口，可见‘搜索职位’、关键词和地点字段及‘查看我们提供的所有机会’，并链接中国区隐私声明与全球站；本页未见职位行，未核实是否仅限中国或涵盖 Evinova。"
  },
  {
    "url": "https://careers.astrazeneca.com/",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "阿斯利康全球招聘站，标题为 Working at AstraZeneca，有语言切换和业务领域。本次未见职位行。与已有中国站 job-search.astrazeneca.cn 并存。"
  }
]
```

### 赛默飞 `C0035`
- 相关主体：赛默飞生物制药（杭州）有限公司；赛默飞世尔科技（中国）有限公司；赛默飞世尔健康公司
- 中国区：https://jobs.thermofisher.com/cn/zh/china-jobs
- 全球：https://thermofisher.wd5.myworkdayjobs.com/en-US/ThermoFisherCareers
- 候选入口：https://jobs.thermofisher.com/cn/zh/china-jobs
- 公司主页：https://www.thermofisher.com/
- 猎聘公司页：https://m.liepin.com/company/3907472/
- 不扫与筛选：有历史入口与其他单位共用
- 备注：待核：同简称：thermo赛默飞；官网：基线可信域/租户路径；列表待查
- 别名：Thermo 赛默飞；赛默飞；赛默飞世尔科技（中国）有限公司；赛默飞健康
- 原编号：U0125；U0166；U0195
- 来源：医疗相关；companies_md_foreign；JD基线
- 来源编号：医疗相关:103；医疗相关:151；scope-180.csv:22；在招全表:102；医疗相关:185
- 来源公司编号：25669；1306；36851
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：Thermo Fisher

```json
[
  {
    "url": "https://jobs.thermofisher.com/cn/zh/china-jobs",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "赛默飞中国职位页，标题为“中国的职位”。正文是未替换的搜索模板，出现“当前没有符合您搜索条件的空缺职位”，不能据此判定无职位。与 U0166 共用，未单列杭州工厂或赛默飞世尔健康公司。"
  },
  {
    "url": "https://m.liepin.com/company/3907472/",
    "bucket": "liepin_company_urls",
    "status": "历史页面可读·待核",
    "observed_on": "2026-12-23",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0166"
  },
  {
    "url": "https://thermofisher.wd5.myworkdayjobs.com/en-US/ThermoFisherCareers",
    "bucket": "official_global_urls",
    "status": "本次访问受限",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 429，页面为“Security Check”，要求启用 JavaScript 和 cookies。未见赛默飞世尔招聘正文，无法确认中国主体、招聘导航、职位或地域。"
  },
  {
    "url": "https://www.thermofisher.com/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://jobs.thermofisher.com/cn/zh/china-jobs",
    "bucket": "official_candidate_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题为‘中国的职位｜赛默飞中国职位’，正文有‘中国职位’及赛默飞世尔科技名称。结果区的‘无搜索结果’仍带未渲染的关键词和地点占位符；未见职位行，不能据此判定零职位。"
  }
]
```

### 凯西 `C0036`
- 相关主体：凯西医药咨询（上海）有限公司
- 中国区：https://careers.chiesi.com/cn
- 候选入口：https://careers.chiesi.com/
- 别名：Chiesi Group 凯西医药咨询；凯西医药咨询(上海)有限公司
- 原编号：U0128
- 来源：医疗相关
- 来源编号：医疗相关:106；医疗相关:255
- 来源公司编号：23762；18449
- 官网状态：有候选入口·待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://careers.chiesi.com/",
    "bucket": "official_candidate_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "凯西招聘站域名打开成功。正文主要为样式，可见 job、career 字样，本次未见职位行或中国地点，未单列凯西医药咨询（上海）有限公司。"
  },
  {
    "url": "https://careers.chiesi.com/cn",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "凯西招聘站中国路径。正文主要是样式，本次未见职位行或公司职位名称。与已有 careers.chiesi.com 并存。"
  }
]
```

### 第一三共 `C0037`
- 相关主体：第一三共（中国）投资有限公司；第一三共制药（上海）有限公司
- 中国区：https://daiichisankyo.cnstaff.com/recruit
- 候选入口：https://www.daiichisankyo.com/careers/
- 不扫与筛选：有历史入口与其他单位共用
- 备注：待核：多主体：第一三共
- 别名：Daiichi Sankyo China 第一三共中国；第一三共 Daiichi Sankyo
- 原编号：U0130；U0293
- 来源：医疗相关；image_added_11
- 来源编号：医疗相关:108；scope-180.csv:173；医疗相关:300
- 来源公司编号：18133；8793
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.daiichisankyo.com/careers/",
    "bucket": "official_candidate_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "第一三共职业页，标题为 Careers。页面提示需启用 JavaScript，本次未见职位列表。与第一三共制药（上海）共用，未单列投资公司。"
  },
  {
    "url": "https://www.daiichisankyo.com/careers/",
    "bucket": "official_candidate_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "第一三共职业页，标题为 Careers。页面提示需启用 JavaScript，本次未见职位列表。与第一三共（中国）投资有限公司共用，未单列上海制药公司。"
  },
  {
    "url": "https://daiichisankyo.cnstaff.com/recruit",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认第一三共中国招聘页。官网「人才招聘」会链回首页。"
  }
]
```

### 晖致医药 `C0042`
- 相关主体：晖致医药有限公司
- 中国区：https://careersite.tupu360.com/Viatris/；https://careersite.tupu360.com/Viatris/position/index?recruitmentType=SOCIALRECRUITMENT
- 全球：https://www.viatris.com/en/careers
- 公司主页：https://www.viatris.com.cn/
- 不扫与筛选：中国区 Tupu360 社招；须翻页并以 positionTotal 核对全量；不扫 CAMPUSRECRUITMENT
- 备注：官网：基线可信域/租户路径；列表待查
- 别名：晖致医药；晖致（Viatris）
- 原编号：U0143
- 来源：医疗相关；companies_md_foreign；JD基线
- 来源编号：医疗相关:123；scope-180.csv:18；在招全表:29；在招全表:33；在招全表:57；在招全表:70；在招全表:109
- 来源公司编号：14325
- 官网状态：有已核实入口
- 猎聘状态：缺入口线索
- 归类提示：外企
- 品牌：Viatris

```json
[
  {
    "url": "https://careersite.tupu360.com/Viatris/",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 200，但 HTML 无可见文字或标题；仅凭此页无法确认晖致身份、招聘导航、职位或地域。"
  },
  {
    "url": "https://careersite.tupu360.com/Viatris/position/index?recruitmentType=SOCIALRECRUITMENT",
    "bucket": "official_cn_urls",
    "status": "可见职位列表",
    "source": "公开页面直访复核",
    "note": "页面描述为“晖致”，有“晖致官网”和“社会招聘”导航。职位表可见“医学信息沟通专员-遂宁”（四川省-遂宁）及北京职位，工作城市筛选含全国及中国多地。",
    "observed_on": "2026-12-23"
  },
  {
    "url": "https://www.viatris.com.cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.viatris.com/en/careers",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "晖致全球职业页，标题为 Careers | Viatris。本次正文主要是样式，未见职位行。与已有中国图谱社招并存。"
  }
]
```

### 勃林格殷格翰 `C0044`
- 相关主体：勃林格殷格翰（中国）投资有限公司
- 中国区：https://www.boehringer-ingelheim.cn/careers/jobs
- 候选入口：https://campus.51job.com/BI/recruitSociety.html
- 公司主页：https://www.boehringer-ingelheim.cn/
- 备注：待核：同简称：勃林格殷格翰
- 别名：勃林格殷格翰；勃林格殷格翰（中国）投资有限公司
- 原编号：U0145
- 来源：医疗相关；companies_md_foreign
- 来源编号：医疗相关:125；scope-180.csv:4
- 来源公司编号：16553
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索
- 归类提示：外企
- 品牌：Boehringer Ingelheim

```json
[
  {
    "url": "https://campus.51job.com/BI/recruitSociety.html",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "51job 页标题为“勃林格殷格翰（中国）投资有限公司”，有“社会招聘”“如何申请”和工作地点搜索。列表仅见表头及“共有x个”“第1/x页”占位符，未见职位行或具体工作地点。"
  },
  {
    "url": "https://www.boehringer-ingelheim.cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.boehringer-ingelheim.cn/careers/jobs",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "勃林格殷格翰中国招聘页，标题为「搜索与申请」。本次未见具体职位行，未单列中国投资公司。"
  }
]
```

### 优时比 `C0045`
- 相关主体：优时比贸易（上海）有限公司
- 中国区：https://www.ucbchina.com/Careers
- 全球：https://careers.ucb.com/global/en
- 别名：优时比；优时比 UCB
- 原编号：U0147
- 来源：医疗相关；image_added_11
- 来源编号：医疗相关:127；scope-180.csv:177
- 来源公司编号：8467
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://careers.ucb.com/global/en",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "优时比全球招聘站，标题为 Careers at UCB。本次未见职位行或中国地点，未单列优时比贸易（上海）有限公司。"
  },
  {
    "url": "https://www.ucbchina.com/Careers",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "优时比中国招聘页，标题为「招聘」。本次正文主要是 Cookie 声明，未见职位行。与已有全球站 careers.ucb.com 并存。"
  }
]
```

### 百济神州 `C0052`
- 相关主体：百济神州（北京）生物科技有限公司；百济神州生物药业有限公司
- 中国区：https://app.mokahr.com/apply/beigene/98934?sourceToken=ac8c1724c2ec857aed0ae5d025631e2a#/jobs
- 全球：https://beigene.wd5.myworkdayjobs.com/en-US/BeiGene
- 不扫与筛选：有历史入口与其他单位共用
- 备注：待核：同简称：beigene百济神州；多主体：百济神州
- 别名：beigene 百济神州；百济神州
- 原编号：U0155；U0281
- 来源：医疗相关；companies_md_domestic
- 来源编号：医疗相关:136；scope-180.csv:78；医疗相关:286
- 来源公司编号：6048；14865
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索
- 归类提示：内资
- 业务：创新生物药；成都研发／运营布局

```json
[
  {
    "url": "https://beigene.wd5.myworkdayjobs.com/en-US/BeiGene",
    "bucket": "official_global_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "Workday 返回 HTTP 200，页面元描述以 BeOne 自称并介绍其全球业务；无可提取正文或招聘导航，不能确认职位覆盖范围、中国区岗位或队列中的两个法人。"
  },
  {
    "url": "https://app.mokahr.com/apply/beigene/98934?sourceToken=ac8c1724c2ec857aed0ae5d025631e2a#/jobs",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认百济神州中国职位列表在此 Moka 页。beigene.com.cn 连接被关闭。"
  }
]
```

### 艾昆纬 `C0054`
- 相关主体：艾昆纬医药科技（上海）有限公司；艾昆纬企业管理咨询(上海)有限公司
- 中国区：https://jobs.iqvia.cn/jobs
- 候选入口：https://jobs.iqvia.com/search-jobs
- 公司主页：https://www.iqvia.com/
- 猎聘公司页：https://www.liepin.com/company-jobs/8171164/
- 不扫与筛选：有历史入口与其他单位共用
- 备注：待核：艾昆纬沪两主体
- 别名：IQVIA 艾昆纬；艾昆纬；艾昆纬医药科技（上海）有限公司；艾昆纬企业管理咨询（上海）有限公司；IQVIA艾昆纬中国
- 原编号：U0161；U0295
- 来源：医疗相关；companies_md_foreign；JD基线
- 来源编号：医疗相关:144；scope-180.csv:26；在招全表:8；医疗相关:302；医疗相关:375
- 来源公司编号：4118；8463；320
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：IQVIA

```json
[
  {
    "url": "https://jobs.iqvia.com/search-jobs",
    "bucket": "official_candidate_urls",
    "status": "本次访问受限",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 403，页面标题 Just a moment...，要求启用 JavaScript 和 Cookie 才能继续；未见招聘内容，未核实中国或全球范围。"
  },
  {
    "url": "https://www.iqvia.com/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company-jobs/8171164/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0161"
  },
  {
    "url": "https://jobs.iqvia.cn/jobs",
    "bucket": "official_cn_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "IQVIA 中国职位搜索，标题为搜索 IQVIA 的工作机会。地点筛选项含 China，页面写出 179 个职位，可见临床类职位类别。未单列艾昆纬企业管理咨询(上海)有限公司或艾昆纬医药科技（上海）有限公司。"
  }
]
```

### Servier施维雅 `C0055`
- 相关主体：施维雅（天津）制药有限公司
- 中国区：https://www.servier.com.cn/social-recruitment/servier/47734#/jobs?keyword=&page=1&anchorName=jobsList
- 候选入口：https://servier.com/en/careers/
- 别名：Servier施维雅；施维雅(天津)制药有限公司；servier 施维雅
- 原编号：U0163
- 来源：医疗相关
- 来源编号：医疗相关:146；医疗相关:284
- 来源公司编号：4040；14995
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://servier.com/en/careers/",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "施维雅职业页，标题为 Join us on a journey that truly matters。本次未见职位行，未单列施维雅（天津）制药有限公司。"
  },
  {
    "url": "https://www.servier.com.cn/social-recruitment/servier/47734",
    "status": "非招聘入口",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户改为带职位列表锚点的同一社会招聘页。"
  },
  {
    "url": "https://www.servier.com.cn/social-recruitment/servier/47734#/jobs?keyword=&page=1&anchorName=jobsList",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认施维雅中国社会招聘的职位列表锚点。"
  }
]
```

### 辉瑞 `C0056`
- 相关主体：辉瑞制药有限公司；辉瑞（中国）研究开发有限公司；辉瑞投资有限公司
- 中国区：https://careersite.tupu360.com/pfizer/position/index?recruitmentType=SOCIALRECRUITMENT
- 全球：https://pfizer.wd1.myworkdayjobs.com/en-US/PfizerCareers
- 公司主页：https://www.pfizer.com/
- 猎聘公司页：https://www.liepin.com/company-jobs/7871326/
- 不扫与筛选：Tupu360 社招；不扫 pfizercampus；有历史入口与其他单位共用
- 备注：官网：基线可信域/租户路径；列表待查
- 别名：Pfizer 辉瑞制药；辉瑞；辉瑞制药有限公司；辉瑞中国；辉瑞投资
- 原编号：U0164；U0211；U0312
- 来源：医疗相关；companies_md_foreign；JD基线
- 来源编号：医疗相关:148；scope-180.csv:3；在招全表:12；在招全表:13；在招全表:34；在招全表:59；在招全表:60；在招全表:61；在招全表:62；在招全表:98；在招全表:118；在招全表:137；在招全表:154；已确认下架:4；已确认下架:14；已确认下架:15；已确认下架:16；已确认下架:40；已确认下架:41；已确认下架:42；医疗相关:202；医疗相关:319
- 来源公司编号：1083；32780；6059
- 官网状态：有已核实入口
- 猎聘状态：有已核实入口
- 归类提示：外企
- 品牌：Pfizer

```json
[
  {
    "url": "https://careersite.tupu360.com/pfizer/position/index?recruitmentType=SOCIALRECRUITMENT",
    "bucket": "official_cn_urls",
    "status": "可见职位列表",
    "source": "公开页面直访复核",
    "note": "页面描述为“辉瑞”，有“社招职位”和工作地点筛选。可见“医药信息沟通主管”（北京）及带“辉瑞制药”字样的广州职位，地域明确为中国多地。",
    "observed_on": "2026-12-23"
  },
  {
    "url": "https://www.pfizer.com/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://pfizer.wd1.myworkdayjobs.com/en-US/PfizerCareers",
    "bucket": "official_global_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 200，仅描述提及 Pfizer careers 和 global community，正文无文本；未确认中国法人、招聘导航、职位行或实际地域范围。"
  },
  {
    "url": "https://careersite.tupu360.com/pfizer/position/index?recruitmentType=SOCIALRECRUITMENT",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "辉瑞中国图谱社招。标题为职位列表，有社招职位和工作地点筛选，筛选项含上海、北京、成都等中国城市。本次摘录未单列职位名称，也未出现本法人全称。与 U0164 共用，扫列表时按招聘主体筛选。"
  },
  {
    "url": "https://www.liepin.com/company-jobs/7871326/",
    "bucket": "liepin_company_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "https://www.liepin.com/company/7871326/",
    "note": "猎聘公司页工商名称为辉瑞投资有限公司，职位页可见。辉瑞投资已列在本行相关主体中，此页只辅助核对，不另建官网任务。"
  }
]
```

### 艾伯维 `C0058`
- 相关主体：艾伯维医药贸易（上海）有限公司
- 中国区：https://careers.abbvie.com/zh-hans
- 候选入口：https://careers.abbvie.com/；https://careers.abbvie.com/en/
- 公司主页：https://www.abbvie.com.cn/
- 猎聘公司页：https://www.liepin.com/company-jobs/12459453/
- 备注：官网：基线可信域/租户路径；列表待查
- 别名：艾伯维；AbbVie；艾伯维医药贸易（上海）有限公司
- 原编号：U0167
- 来源：医疗相关；companies_md_foreign；JD基线
- 来源编号：医疗相关:153；scope-180.csv:6；在招全表:64；已确认下架:22；已确认下架:26
- 来源公司编号：1304
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：AbbVie

```json
[
  {
    "url": "https://careers.abbvie.com/",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "AbbVie 全球招聘页的推荐职位含旗下 Allergan Aesthetics 的 Sr Medical Infocomm Rep - Medical Aesth（上海，R00156000），另见印度、日本和美国岗位。未注明上海岗位的签约法人。 推荐职位不等同于完整职位列表。"
  },
  {
    "url": "https://careers.abbvie.com/en/",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "AbbVie 英文全球招聘页可见上海 Sr Medical Infocomm Rep - Medical Aesth（R00156000）及印度 Legal Counsel 等职位，与根网址展示的推荐职位重复。未注明上海岗位的签约法人。 推荐职位不等同于完整职位列表。"
  },
  {
    "url": "https://www.abbvie.com.cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company-jobs/12459453/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0167"
  },
  {
    "url": "https://careers.abbvie.com/zh-hans",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认艾伯维中文招聘站。abbvie.com.cn/careers 是 404。"
  }
]
```

### 诺华 `C0060`
- 相关主体：北京诺华制药有限公司
- 中国区：https://novartis.moseeker.com/site/249
- 候选入口：https://www.novartis.com/careers/career-search
- 公司主页：https://www.novartis.com.cn/
- 猎聘公司页：https://www.liepin.com/company/8876145/
- 不扫与筛选：仓寻／仟寻；另有全球 Workday
- 备注：官网：基线可信域/租户路径；列表待查
- 别名：诺华制药；诺华；诺华（Novartis）；北京诺华制药有限公司
- 原编号：U0170
- 来源：医疗相关；companies_md_foreign；JD基线
- 来源编号：医疗相关:158；scope-180.csv:14；在招全表:42；在招全表:166
- 来源公司编号：979
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：Novartis

```json
[
  {
    "url": "https://novartis.moseeker.com/site/249",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "source": "公开页面直访复核",
    "note": "页面提示需启用 JavaScript；返回的站点配置含‘诺华主页’、‘诺华中国’及 MoSeeker 为诺华中国招聘系统指定供应商的说明，也配置了‘职位列表’链接。实际渲染的入口及职位行未验证，不能确认北京法人。",
    "observed_on": "2026-12-23"
  },
  {
    "url": "https://www.novartis.com.cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company/8876145/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0170"
  },
  {
    "url": "https://www.novartis.com/careers/career-search",
    "bucket": "official_candidate_urls",
    "status": "本次访问受限",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 403，页面标题为 Just a moment...，提示启用 JavaScript 和 Cookie 才能继续。未见诺华招聘导航、职位或地区范围。"
  }
]
```

### 精鼎医药 `C0061`
- 相关主体：精鼎医药研究开发（上海）有限公司；精鼎医药研究开发有限公司
- 中国区：https://jobs.parexel.com.cn/%e4%bd%8d%e7%bd%ae/%e4%b8%ad%e5%9b%bd-%e8%81%8c%e4%bd%8d/877/1814991/2；https://jobs.parexel.com.cn/search-jobs
- 候选入口：https://jobs.parexel.com.cn/search-jobs
- 公司主页：https://www.parexel.com.cn/
- 猎聘公司页：https://www.liepin.com/company-jobs/3456797/
- 不扫与筛选：有历史入口与其他单位共用
- 备注：待核：同简称：精鼎医药
- 别名：精鼎医药；精鼎医药（Parexel）；精鼎医药研究开发（上海）有限公司
- 原编号：U0171；U0188
- 来源：医疗相关；companies_md_foreign；JD基线
- 来源编号：医疗相关:159；scope-180.csv:27；在招全表:18；在招全表:20；医疗相关:176
- 来源公司编号：985；38119
- 官网状态：有已核实入口
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：Parexel

```json
[
  {
    "url": "https://jobs.parexel.com.cn/search-jobs",
    "bucket": "official_candidate_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题标明 Parexel，正文有“精鼎医药”“中国职位”。可见 Statistical Programmer I（成都）和 China, Remote 职位，也有南非等海外职位；非仅限上海或中国的列表。"
  },
  {
    "url": "https://www.parexel.com.cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company-jobs/3456797/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0171"
  },
  {
    "url": "https://jobs.parexel.com.cn/%e4%bd%8d%e7%bd%ae/%e4%b8%ad%e5%9b%bd-%e8%81%8c%e4%bd%8d/877/1814991/2",
    "bucket": "official_cn_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "https://jobs.parexel.com.cn/sitemap",
    "note": "官网网页地图直接指向中国地区职位列表，可读两页21条及附加工作地点，适合补充全球搜索入口。"
  },
  {
    "url": "https://jobs.parexel.com.cn/search-jobs",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "精鼎医药中国职位搜索，标题含 Parexel 与精鼎医药。本次正文先见招聘诈骗提示和搜索入口，摘录中未见职位行。与 U0171 共用，未单列精鼎医药研究开发有限公司。"
  }
]
```

### 欧加隆 `C0062`
- 相关主体：欧加隆（上海）医药科技有限公司
- 中国区：https://organon.zhiye.com/alljob/?o=2；https://organon.zhiye.com/Social；https://jobs.organon.com/cn/zh/search-results?keywords=
- 公司主页：https://www.organonchina.com.cn/
- 猎聘公司页：https://m.liepin.com/company/12981529/；https://www.liepin.com/company-jobs/12981529/
- 不扫与筛选：北森社招；另有全球 Phenom
- 别名：欧加隆；欧加隆（上海）医药科技有限公司
- 原编号：U0172
- 来源：医疗相关；companies_md_foreign
- 来源编号：医疗相关:160；scope-180.csv:8
- 来源公司编号：974
- 官网状态：有已核实入口
- 猎聘状态：有已核实入口
- 归类提示：外企
- 品牌：Organon China

```json
[
  {
    "url": "https://m.liepin.com/company/12981529/",
    "bucket": "liepin_company_urls",
    "status": "历史页面可读·待核",
    "observed_on": "2026-12-23",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0172"
  },
  {
    "url": "https://organon.zhiye.com/alljob/?o=2",
    "bucket": "official_cn_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题和页脚标明欧加隆（上海）医药科技有限公司；全部职位页可见中国区城市筛选，以及医药信息专员-CV大连（J10712）、Associate Specialist, Payroll Accounting（上海，J10751）等职位行。页面标为第 1/3 页。"
  },
  {
    "url": "https://organon.zhiye.com/Social",
    "bucket": "official_cn_urls",
    "status": "可见职位列表",
    "source": "公开页面直访复核",
    "note": "标题和页脚标明欧加隆（上海）医药科技有限公司；社会招聘页可见中国区城市筛选，以及医药信息专员-CV大连（J10712）、District Manager-Retail 广州（J10752）等职位行。页面标为第 1/3 页。",
    "observed_on": "2026-12-23"
  },
  {
    "url": "https://www.organonchina.com.cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company-jobs/12981529/",
    "bucket": "liepin_company_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "https://m.liepin.com/company/12981529/",
    "note": "欧加隆(上海)医药科技有限公司桌面职位列表实测1页27条，较移动端首屏20条完整。"
  },
  {
    "url": "https://jobs.organon.com/cn/zh/search-results?keywords=",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认欧加隆中文职位搜索。careers.organon.com 证书协议不匹配。与已有智联微站并存。"
  }
]
```

### GSK葛兰素史克 `C0063`
- 相关主体：葛兰素史克（中国）投资有限公司
- 中国区：https://app.mokahr.com/apply/gsk/148067
- 候选入口：https://jobs.gsk.com/
- 公司主页：https://www.gsk-china.com/
- 猎聘公司页：https://www.liepin.com/company-jobs/8480351/
- 不扫与筛选：中国区 Moka；以公开可访问页面核实分页；未能核实完整时标部分或受限；不扫校招 140114
- 备注：官网：基线可信域/租户路径；列表待查
- 别名：GSK葛兰素史克；GSK；葛兰素史克（中国）投资有限公司
- 原编号：U0174
- 来源：医疗相关；companies_md_foreign；JD基线
- 来源编号：医疗相关:162；scope-180.csv:17；在招全表:54；在招全表:55；在招全表:119；已确认下架:39
- 来源公司编号：952
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：GSK

```json
[
  {
    "url": "https://www.gsk-china.com/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company-jobs/8480351/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0174"
  },
  {
    "url": "https://app.mokahr.com/apply/gsk/148067",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题为“葛兰素史克（中国）投资有限公司 - 社会招聘”；中国主体明确，正文仅公司名与 Moka，无招聘导航、职位行或地点范围。"
  },
  {
    "url": "https://jobs.gsk.com/",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "跳转到 GSK 招聘英文入口，页面有 Explore job opportunities at GSK 和 Search results 链接。落地页路径为 /gb/en，文案描述 GSK 为全球公司；未见职位行或中国区导航，未核实搜索覆盖范围。"
  }
]
```

### 葛兰素史克 `C0068`
- 相关主体：葛兰素史克集团；英国葛兰素史克公司；葛兰素史克日用保健品（中国）有限公司
- 中国区：https://www.gsk-china.com/zh-cn/careers/experienced-professionals/
- 全球：https://jobs.gsk.com/gb/en
- 不扫与筛选：有历史入口与其他单位共用
- 备注：待核：同简称：葛兰素史克
- 别名：葛兰素史克
- 原编号：U0234；U0276；U0296
- 来源：医疗相关
- 来源编号：医疗相关:226；医疗相关:280；医疗相关:303
- 来源公司编号：28528；15908；8385
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.gsk-china.com/zh-cn/careers/experienced-professionals/",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "葛兰素史克中国官网“经验丰富的专业人士”页，有输入职位、输入地点和搜索。本页未见职位行，未单列本法人。与 U0174 的中国区入口并行。"
  },
  {
    "url": "https://jobs.gsk.com/gb/en",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "GSK 全球招聘站打开后为英国英文页 jobs.gsk.com/gb/en，标题为 Careers at GSK。本次未见中国职位行。"
  }
]
```

### 复星医药 `C0073`
- 相关主体：上海复星医药（集团）股份有限公司
- 中国区：https://www.moseeker.com/index.php/positions/index/cid/5523207；https://www.moseeker.com/index.php/positions/index/cid/5523207/tid/65713
- 单岗：https://www.moseeker.com/index.php/position/index/pid/3502104
- 备注：官网：第三方ATS单岗线索；无已核实列表
- 别名：复星医药
- 原编号：U0300
- 来源：医疗相关；companies_md_domestic；JD基线
- 来源编号：医疗相关:307；scope-180.csv:84；在招全表:66；在招全表:67；在招全表:68；已确认下架:7；已确认下架:45
- 来源公司编号：6460
- 官网状态：有已核实入口
- 猎聘状态：缺入口线索
- 归类提示：内资
- 业务：综合药企／健康产业；数字化布局

```json
[
  {
    "url": "https://www.moseeker.com/index.php/position/index/pid/3502104",
    "bucket": "official_job_urls",
    "status": "历史页面可读·待核",
    "observed_on": "2026-12-23",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0300"
  },
  {
    "url": "https://www.moseeker.com/index.php/positions/index/cid/5523207",
    "bucket": "official_cn_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "仟寻页标题为“复星医药 招聘职位列表”，有“在招职位”及搜索入口。可见复星医药集团“财务共享中心实习生”（上海徐汇区），也有子公司职位，地点含北京、上海、香港等。"
  },
  {
    "url": "https://www.moseeker.com/index.php/positions/index/cid/5523207/tid/65713",
    "bucket": "official_cn_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "https://www.moseeker.com/index.php/team/index/tid/65713/cid/5523207",
    "note": "复星医药集团团队页的在招职位链接可直接读取16条，包含总列表首屏未展示的3个上海AI产品岗。仅覆盖集团团队，不能替代全公司入口。"
  }
]
```

### 泰格医药 `C0074`
- 相关主体：杭州泰格医药科技股份有限公司
- 中国区：https://tigermed.zhiye.com/
- 单岗：https://tigermed.zhiye.com/socialxq?jobId=510947146
- 猎聘公司页：https://m.liepin.com/company/7877522/
- 备注：官网：基线可信域/租户路径；列表待查
- 别名：泰格医药
- 原编号：U0302
- 来源：医疗相关；companies_md_domestic；JD基线
- 来源编号：医疗相关:309；scope-180.csv:93；在招全表:26；在招全表:27；在招全表:28；在招全表:125；在招全表:146；已确认下架:8；已确认下架:9；待审附录:5
- 来源公司编号：6576
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：临床 CRO

```json
[
  {
    "url": "https://m.liepin.com/company/7877522/",
    "bucket": "liepin_company_urls",
    "status": "历史页面可读·待核",
    "observed_on": "2026-12-23",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0302"
  },
  {
    "url": "https://tigermed.zhiye.com/",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 200，标题为“杭州泰格医药科技股份有限公司”，HTML 无正文。未见招聘导航或职位行，无法确认中国区或全球范围。"
  },
  {
    "url": "https://tigermed.zhiye.com/socialxq?jobId=510947146",
    "bucket": "official_job_urls",
    "status": "历史页面可读·待核",
    "observed_on": "2026-12-23",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0302"
  }
]
```

### 迈瑞医疗 `C0075`
- 相关主体：深圳迈瑞生物医疗电子股份有限公司
- 中国区：https://www.mindray.com/cn/career/career-search
- 猎聘公司页：https://www.liepin.com/company/7898965/；https://www.liepin.com/company-jobs/7898965/
- 不扫与筛选：官方社会招聘搜索页面；未验证动态加载和分页，静态 0 不代表无岗位
- 别名：迈瑞医疗
- 原编号：U0304
- 来源：医疗相关；companies_md_domestic
- 来源编号：医疗相关:311；scope-180.csv:43
- 来源公司编号：6364
- 官网状态：有已核实入口
- 猎聘状态：有已核实入口
- 归类提示：内资
- 业务：生命信息／IVD／影像等综合器械

```json
[
  {
    "url": "https://www.mindray.com/cn/career/career-search",
    "bucket": "official_cn_urls",
    "status": "入口已核实",
    "observed_on": "2026-12-23",
    "source": "直接复核公开招聘页"
  },
  {
    "url": "https://www.liepin.com/company/7898965/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0304"
  },
  {
    "url": "https://www.liepin.com/company-jobs/7898965/",
    "bucket": "liepin_company_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "https://www.liepin.com/company/7898965/",
    "note": "迈瑞医疗简介工商名称吻合，职位直链可读，另有成都筛选页 https://www.liepin.com/company-jobs/7898965/city-280020/ 。"
  }
]
```

### 信达生物 `C0077`
- 相关主体：信达生物制药（苏州）有限公司
- 中国区：https://innoventbio.zhiye.com/
- 猎聘公司页：https://www.liepin.com/company-jobs/5970779/
- 别名：信达生物
- 原编号：U0310
- 来源：医疗相关；companies_md_domestic
- 来源编号：医疗相关:317；scope-180.csv:81
- 来源公司编号：6280
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：创新生物药

```json
[
  {
    "url": "https://innoventbio.zhiye.com/",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 200，标题为“信达生物制药（苏州）有限公司”，HTML 无正文。未见招聘导航或职位行，无法由公司名称确认岗位地区。"
  },
  {
    "url": "https://www.liepin.com/company-jobs/5970779/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0310"
  }
]
```

### 推想医疗 `C0079`
- 相关主体：推想医疗科技股份有限公司
- 中国区：https://app.mokahr.com/apply/infervision/2064#/
- 猎聘公司页：https://www.liepin.com/company/9208129/
- 别名：推想医疗
- 原编号：U0324
- 来源：医疗相关；companies_md_domestic
- 来源编号：医疗相关:332；scope-180.csv:49
- 来源公司编号：5566
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：医学影像 AI

```json
[
  {
    "url": "https://www.liepin.com/company/9208129/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0324"
  },
  {
    "url": "https://app.mokahr.com/apply/infervision/2064#/",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题为“推想医疗科技股份有限公司 - 社会招聘”；正文仅公司名与 Moka，未见搜索导航或职位行，招聘地域不清。"
  }
]
```

### 九州通 `C0081`
- 相关主体：九州通医药集团股份有限公司
- 中国区：https://app.mokahr.com/social-recruitment/jointown/145418
- 猎聘公司页：https://www.liepin.com/company-jobs/1852098/
- 别名：九州通；九州通医药
- 原编号：U0341
- 来源：医疗相关；companies_md_domestic
- 来源编号：医疗相关:350；scope-180.csv:131
- 来源公司编号：4298
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：医药流通／供应链数字化

```json
[
  {
    "url": "https://www.liepin.com/company-jobs/1852098/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0341"
  },
  {
    "url": "https://app.mokahr.com/social-recruitment/jointown/145418",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题为“九州通医药集团股份有限公司 - 社会招聘”；正文仅公司名与 Moka，未见搜索导航或职位行，招聘地域不清。"
  }
]
```

### 泓博医药 `C0082`
- 相关主体：上海泓博智源医药股份有限公司
- 中国区：https://pharmaresources.zhiye.com/
- 猎聘公司页：https://www.liepin.com/company-jobs/8817985/
- 别名：泓博医药；泓博智源
- 原编号：U0348
- 来源：医疗相关；companies_md_domestic
- 来源编号：医疗相关:358；scope-180.csv:135
- 来源公司编号：1972
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：小分子 CXO／药物化学

```json
[
  {
    "url": "https://pharmaresources.zhiye.com/",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 200，仅标题显示“泓博医药”，HTML 无正文；无法进一步核实法人全称、招聘导航、职位或地域。"
  },
  {
    "url": "https://www.liepin.com/company-jobs/8817985/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0348"
  }
]
```

### 迈克生物 `C0083`
- 相关主体：迈克生物股份有限公司
- 中国区：https://maccura.zhiye.com/
- 猎聘公司页：https://m.liepin.com/company/10072961/
- 别名：迈克生物
- 原编号：U0363
- 来源：医疗相关；companies_md_domestic
- 来源编号：医疗相关:374；医疗相关:376；scope-180.csv:99
- 来源公司编号：971；1079
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：体外诊断／IVD 试剂与仪器；上市

```json
[
  {
    "url": "https://m.liepin.com/company/10072961/",
    "bucket": "liepin_company_urls",
    "status": "历史页面可读·待核",
    "observed_on": "2026-12-23",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0363"
  },
  {
    "url": "https://maccura.zhiye.com/",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 200，标题为“迈克生物股份有限公司社招”，HTML 无正文。可确认社招主题，未见可核实的招聘导航、职位行或地区。"
  }
]
```

### 联影医疗 `C0091`
- 相关主体：联影医疗
- 中国区：https://united-imaging.zhiye.com/
- 候选入口：https://www.united-imaging.com/en/careers/join-us-social
- 猎聘公司页：https://m.liepin.com/company/9808445/
- 备注：官网：基线可信域/租户路径；列表待查
- 别名：联影医疗
- 原编号：U0414
- 来源：companies_md_domestic；JD基线
- 来源编号：scope-180.csv:37；在招全表:103；在招全表:129；在招全表:149；在招全表:150；在招全表:151；待审附录:2；待审附录:3；待审附录:4
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：高端医学影像设备与方案

```json
[
  {
    "url": "https://united-imaging.zhiye.com/",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 200，标题为‘联影网申门户’，但 HTML 无可见正文，未能核实招聘导航、职位列表或中国区与全球范围。"
  },
  {
    "url": "https://www.united-imaging.com/en/careers/join-us-social",
    "bucket": "official_candidate_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "可见 Job Positions at UIH，雇主声明署名 Shanghai United Imaging Healthcare；页面为 Global-English，有 Careers 导航和 Title、All locations、All departments 表头，但未见具体职位或地点选项，无法确认中国或全球职位覆盖。"
  },
  {
    "url": "https://m.liepin.com/company/9808445/",
    "bucket": "liepin_company_urls",
    "status": "限定主体·仅线索",
    "observed_on": "2026-12-23",
    "source": "https://m.liepin.com/company/9808445/",
    "note": "品牌抬头联影医疗，工商全称武汉联影医疗科技有限公司，不能代表其他联影法人。"
  }
]
```

### 科伦药业 `C0104`
- 相关主体：科伦药业
- 中国区：https://kelun.zhiye.com/social；https://kelun.zhiye.com/
- 不扫与筛选：科伦药业社招列表与分页可见；不是科伦博泰站点；独立招聘站以自身社招列表为准；不要将科伦博泰站点记入本行官方入口；有历史入口与其他单位共用
- 备注：官网：基线可信域/租户路径；列表待查
- 别名：科伦药业／科伦博泰；猎头匿名（某成都制药上市公司）
- 原编号：U0453
- 来源：companies_md_domestic；JD基线
- 来源编号：scope-180.csv:79；在招全表:10；在招全表:14
- 官网状态：有已核实入口
- 猎聘状态：缺入口线索
- 归类提示：内资
- 业务：川内药企＋创新药管线

```json
[
  {
    "url": "https://kelun.zhiye.com/social",
    "bucket": "official_cn_urls",
    "status": "入口已核实",
    "observed_on": "2026-12-23",
    "source": "直接复核公开招聘页"
  },
  {
    "url": "https://kelun.zhiye.com/",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "四川科伦药业股份有限公司网申首页可见“社会招聘”“校园招聘”“内部推荐”导航；本页无职位行，招聘地域未标明。"
  },
  {
    "url": "https://www.liepin.com/company/9742365/",
    "status": "主体不符·移出扫描入口",
    "observed_on": "2026-12-23",
    "source": "https://www.liepin.com/company/9742365/",
    "note": "工商全称为四川科伦博泰生物医药股份有限公司；科伦药业仅为控股股东，不应共用招聘入口。"
  }
]
```

### 科伦博泰 `C0105`
- 相关主体：科伦博泰
- 中国区：https://kelunbotai.zhiye.com/search/?o=2；https://kelunbotai.zhiye.com/Social
- 猎聘公司页：https://www.liepin.com/company/9742365/；https://www.liepin.com/company-jobs/9742365/
- 不扫与筛选：科伦博泰招聘系统、职位表和分页可见；筛社会招聘并按实际雇主去重；历史猎聘疑似与科伦药业共用；须核对实际发布主体，不作为本业务线已确认入口；有历史入口与其他单位共用
- 别名：科伦药业／科伦博泰
- 原编号：U0454
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:79
- 官网状态：有已核实入口
- 猎聘状态：有已核实入口
- 归类提示：内资
- 业务：川内药企＋创新药管线

```json
[
  {
    "url": "https://kelunbotai.zhiye.com/search/?o=2",
    "bucket": "official_cn_urls",
    "status": "入口已核实",
    "observed_on": "2026-12-23",
    "source": "直接复核公开招聘页"
  },
  {
    "url": "https://www.liepin.com/company/9742365/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0454"
  },
  {
    "url": "https://kelunbotai.zhiye.com/Social",
    "bucket": "official_cn_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "https://kelunbotai.zhiye.com/search/?o=2",
    "note": "招聘站导航的社会招聘专页，可读4页列表、城市筛选和详情链接；相较综合入口可减少校招、实习混入，仍需辨别集团其他主体。"
  },
  {
    "url": "https://www.liepin.com/company-jobs/9742365/",
    "bucket": "liepin_company_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "https://www.liepin.com/company/9742365/",
    "note": "四川科伦博泰生物医药股份有限公司职位直链，1页2条。"
  }
]
```

### 康弘药业 `C0106`
- 相关主体：康弘药业
- 中国区：https://kanghong.zhiye.com/social/jobs
- 猎聘公司页：https://m.liepin.com/company/7935093/
- 别名：康弘药业
- 原编号：U0455
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:80
- 官网状态：有候选入口·待核
- 猎聘状态：访问异常·待复核
- 归类提示：内资
- 业务：成都本地药企（生物药／眼科等）

```json
[
  {
    "url": "https://kanghong.zhiye.com/social/jobs",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 200，标题为‘康弘招聘’，但 HTML 无可提取正文；未见可核对的招聘导航、职位行或地域范围。"
  },
  {
    "url": "https://m.liepin.com/company/7935093/",
    "bucket": "liepin_company_urls",
    "status": "历史访问受限",
    "observed_on": "2026-12-22",
    "source": "2026-12-22/full-rescan/evidence-194725/unit-coverage.jsonl:U0455"
  }
]
```

### 齐鲁制药 `C0107`
- 相关主体：齐鲁制药
- 中国区：https://qilu-pharma.zhiye.com/social
- 猎聘公司页：https://m.liepin.com/company/8646848/
- 别名：齐鲁制药
- 原编号：U0459
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:86
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：仿创结合大型药企

```json
[
  {
    "url": "https://qilu-pharma.zhiye.com/social",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 200，标题为“齐鲁制药集团有限公司”，HTML 无正文。未见社招导航、职位行或招聘地区。"
  },
  {
    "url": "https://m.liepin.com/company/8646848/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0459"
  }
]
```

### 药明康德 `C0110`
- 相关主体：药明康德（药明系）
- 中国区：https://wuxiapptec.zhiye.com/
- 猎聘公司页：https://m.liepin.com/company/5696000/
- 备注：官网：基线可信域/租户路径；列表待查
- 别名：药明康德；药明康德（药明系）
- 原编号：U0463
- 来源：companies_md_domestic；JD基线
- 来源编号：scope-180.csv:91；在招全表:9；在招全表:69；在招全表:127；在招全表:152；在招全表:153；待审附录:18
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：CXO／研发生产服务（内资服务龙头）

```json
[
  {
    "url": "https://m.liepin.com/company/5696000/",
    "bucket": "liepin_company_urls",
    "status": "历史页面可读·待核",
    "observed_on": "2026-12-23",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0463"
  },
  {
    "url": "https://wuxiapptec.zhiye.com/",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 200，仅标题“药明康德招聘门户”，无可读正文；未见招聘导航、职位行或地域信息。"
  }
]
```

### 康诺亚 `C0111`
- 相关主体：康诺亚
- 中国区：https://keymedbio.zhiye.com/
- 猎聘公司页：https://m.liepin.com/company/9705580/
- 别名：康诺亚
- 原编号：U0464
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:94
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：创新生物药（自免／肿瘤）；港股上市

```json
[
  {
    "url": "https://keymedbio.zhiye.com/",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 200，仅标题显示“康诺亚”，HTML 无正文；未见可确认的招聘导航、职位行或招聘地域。"
  },
  {
    "url": "https://m.liepin.com/company/9705580/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0464"
  }
]
```

### 汇宇制药 `C0115`
- 相关主体：汇宇制药
- 中国区：https://app.mokahr.com/apply/huiyupharma/38920
- 猎聘公司页：https://m.liepin.com/company/9665950/
- 别名：汇宇制药
- 原编号：U0469
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:100
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：抗肿瘤注射剂／创新药

```json
[
  {
    "url": "https://m.liepin.com/company/9665950/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0469"
  },
  {
    "url": "https://app.mokahr.com/apply/huiyupharma/38920",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题为“四川汇宇制药股份有限公司 - 社会招聘”；正文仅公司名与 Moka，未见搜索导航或职位行，招聘地域不清。"
  }
]
```

### 华西海圻 `C0117`
- 相关主体：华西海圻
- 中国区：http://glpcd.zhiye.com/social/jobs
- 猎聘公司页：https://www.liepin.com/company-jobs/8580444/
- 别名：华西海圻
- 原编号：U0477
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:108
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：新药安全性评价／GLP 平台

```json
[
  {
    "url": "http://glpcd.zhiye.com/social/jobs",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "两次自动重定向后落在同一 zhiye.com 子域的 /info 页面，HTTP 200，但返回的 HTML 无可提取正文，未见华西海圻名称、招聘导航或岗位；主体及范围不明。"
  },
  {
    "url": "https://www.liepin.com/company-jobs/8580444/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0477"
  }
]
```

### 倍特药业 `C0120`
- 相关主体：倍特药业
- 中国区：https://btyy.zhiye.com/social/jobs
- 猎聘公司页：https://m.liepin.com/company/7902341/
- 别名：倍特药业
- 原编号：U0495
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:125
- 官网状态：有候选入口·待核
- 猎聘状态：访问异常·待复核
- 归类提示：内资
- 业务：综合药企；数字化转型公开报道较多

```json
[
  {
    "url": "https://btyy.zhiye.com/social/jobs",
    "bucket": "official_cn_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 200，仅标题“倍特药业”，无可读正文；无法确认社招入口、列表或地域。"
  },
  {
    "url": "https://m.liepin.com/company/7902341/",
    "bucket": "liepin_company_urls",
    "status": "历史访问受限",
    "observed_on": "2026-12-23",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0495"
  }
]
```

### 安斯泰来 `C0124`
- 相关主体：安斯泰来 Astellas
- 中国区：https://www.astellas.com/en/careers/china-recruitment
- 候选入口：https://www.astellas.com/en/careers
- 原编号：U0504
- 来源：image_added_11
- 来源编号：scope-180.csv:172
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.astellas.com/en/careers",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "安斯泰来职业页，标题为 Careers。页面声明面向医疗专业人士或科研读者，本次未见职位行或中国地点。"
  },
  {
    "url": "https://www.astellas.com/en/careers/china-recruitment",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认安斯泰来中国招聘页。astellas.com.cn 会跳到全球职业页。"
  }
]
```

### 默克 `C0125`
- 相关主体：德国默克医药（Merck KGaA Healthcare）｜默克投资（中国）有限公司
- 中国区：https://careers.merckgroup.com/cn/zh/home
- 全球：https://careers.merckgroup.com/global/en/search-results?m=3
- 别名：默克投资（中国）有限公司；默克
- 原编号：U0004
- 来源：医疗相关
- 来源编号：医疗相关:134
- 来源公司编号：5277
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://careers.merckgroup.com/cn/zh/home",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "Edge 窗口直访",
    "note": "Edge 窗口从 merckgroup.com/cn-zh/careers.html 跳到此页。标题为「职业发展 | Merck」，可见「立即加入我们」「在校学生」「加入人才专区」。本次摘录未见具体职位行。命令行访问原地址被拒绝。"
  },
  {
    "url": "https://careers.merckgroup.com/global/en/search-results?m=3",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认默克职位搜索在此页。中国职业首页仍保留。"
  }
]
```

### HUTCHMED 和黄医药 `C0200`
- 相关主体：和记黄埔医药(上海)有限公司
- 中国区：https://recruit.hutch-med.com/social-recruitment/hutchmed/140975?locale=zh-CN#/jobs?keyword=
- 别名：HUTCHMED 和黄医药
- 原编号：U0118
- 来源：医疗相关
- 来源编号：医疗相关:96
- 来源公司编号：27587
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://recruit.hutch-med.com/social-recruitment/hutchmed/140975?locale=zh-CN#/jobs?keyword=",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认和黄医药社会招聘职位列表。hutch-med.com/join-us 正文为空。"
  }
]
```

### 参天 `C0219`
- 相关主体：参天制药(中国)有限公司
- 中国区：https://app.mokahr.com/social-recruitment/santen/99365#/jobs
- 全球：https://careers.smartrecruiters.com/Santen
- 候选入口：https://www.santen.com/en/careers
- 别名：参天；参天制药（中国）有限公司
- 原编号：U0160
- 来源：医疗相关
- 来源编号：医疗相关:143；医疗相关:243
- 来源公司编号：5273；23336
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.santen.com/en/careers",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "参天全球职业页，标题为 Careers | Santen，并链到 SmartRecruiters。本次未见职位行。"
  },
  {
    "url": "https://careers.smartrecruiters.com/Santen",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "参天 SmartRecruiters 招聘页，标题为 Careers at Santen。本次未见具体职位行或中国地点。"
  },
  {
    "url": "https://app.mokahr.com/social-recruitment/santen/99365#/jobs",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认参天中国职位列表在此 Moka 页。santen.cn 打开超时。"
  }
]
```

### teva 梯瓦 `C0292`
- 相关主体：梯瓦医药信息咨询（上海）有限公司
- 中国区：https://www.teva.cn/career/
- 全球：https://www.careers.teva/careers
- 别名：teva 梯瓦
- 原编号：U0259
- 来源：医疗相关
- 来源编号：医疗相关:259
- 来源公司编号：18477
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.careers.teva/careers",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "梯瓦全球招聘站，标题为 Careers at Teva Pharmaceutical。本次未见职位行或中国地点。"
  },
  {
    "url": "https://www.teva.cn/career/",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "梯瓦中国职业发展页，标题为「职业发展 | 中国」。本次正文主要是页脚样式，未见职位行。"
  }
]
```

### 大冢制药 Otsuka `C0469`
- 相关主体：大冢制药 Otsuka
- 中国区：https://www.otsuka.com.cn/join-us/index.html
- 原编号：U0505
- 来源：image_added_11
- 来源编号：scope-180.csv:175
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.otsuka.com.cn/join-us/index.html",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认大冢中国加入我们页。careers.otsuka.com 不用收录。"
  }
]
```

### 纽迪希亚 `C0485`
- 相关主体：纽迪希亚（达能旗下品牌，本次未核实中国法人全称）
- 中国区：https://careers.danone.com.cn/social-recruitment/danone/172291/#/jobs?page=1&anchorName=jobsList
- 全球：https://careers.danone.com/en-global/home.html
- 不扫与筛选：达能集团招聘站，有地点选择和 JOBS。本次未见纽迪希亚或中国职位行。
- 备注：北京广渠家园名单中的纽迪希亚。nutricia.com.cn 本次返回 403。
- 别名：纽迪希亚；Nutricia；达能 Danone
- 来源：北京外资药企名单
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://careers.danone.com/en-global/home.html",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "达能集团招聘站，标题为 Danone Careers，有地点选择和 JOBS。纽迪希亚是达能营养品牌；本次未见纽迪希亚或中国职位行。"
  },
  {
    "url": "https://careers.danone.com.cn/social-recruitment/danone/172291/#/jobs?page=1&anchorName=jobsList",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认达能中国职位列表可打开。纽迪希亚是达能营养品牌；nutricia.com.cn 没有职位列表。"
  }
]
```

### 雀巢 `C0486`
- 相关主体：雀巢（本次未核实中国法人全称）
- 中国区：https://app.mokahr.com/social-recruitment/nestlegcr/91898?locale=zh-CN#/jobs?page=1&anchorName=jobsList
- 不扫与筛选：nestlejobs.com 标题为 Nestlé Careers，有 Job Search，打开后是美国职位站。本次未见中国职位。
- 备注：北京望京名单中的雀巢。nestle.com.cn 在 Edge 窗口停在安全检查。nutricia.com.cn 是纽迪希亚中国官网，本次未见职位列表。
- 别名：雀巢；Nestlé
- 来源：北京外资药企名单
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.nestlejobs.com/",
    "status": "非招聘入口",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认中国职位不在此美国站，改到雀巢 Moka 中国职位列表。"
  },
  {
    "url": "https://app.mokahr.com/social-recruitment/nestlegcr/91898?locale=zh-CN#/jobs?page=1&anchorName=jobsList",
    "bucket": "official_cn_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认雀巢中国职位列表在此 Moka 页。原先的 nestle.com.cn 打不开，nestlejobs.com 是美国职位站。"
  }
]
```

## 只有全球站

### 强生 `C0001`
- 相关主体：强生创新制药｜强生创新制药有限公司；强生医疗科技（MedTech）｜强生（中国）医疗器材有限公司；强生（中国）投资有限公司；强生医疗科技｜DePuy Synthes
- 全球：https://jj.wd5.myworkdayjobs.com/en-US/JJ；https://www.careers.jnj.com/en/jobs/?search=&country=&origin=global
- 公司主页：https://www.jnj.com/
- 猎聘公司页：https://www.liepin.com/company-jobs/9322625/
- 不扫与筛选：careers.jnj.com.cn 与 chinacampus.jnj.com.cn 为校招线索，不作为社招来源；有历史入口与其他单位共用
- 备注：官网：集团共用入口线索；需按本业务线筛选
- 别名：强生创新制药有限公司；强生创新制药；强生（中国）投资有限公司；Johnson & Johnson MedTech 强生医疗；强生(中国)投资有限公司；强生；强生（中国）医疗器材有限公司；强生医疗器材；强生创新医疗；强生／DePuy Synthes
- 原编号：U0001；U0002；U0006；U0521
- 来源：医疗相关；边界待核；companies_md_foreign；JD基线
- 来源编号：医疗相关:67；医疗相关:138；医疗相关:244；边界待核:39；scope-180.csv:2；医疗相关:114；医疗相关:187；在招全表:2；在招全表:3；已确认下架:43
- 来源公司编号：38040；6505；22842；6353；18051；36785
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：Johnson & Johnson MedTech

```json
[
  {
    "url": "https://jj.wd5.myworkdayjobs.com/en-US/JJ",
    "bucket": "official_global_urls",
    "status": "本次访问受限",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 429，返回 Security Check，要求启用 JavaScript 和 Cookie 才能继续。招聘主体、职位和地区范围均未能核实。"
  },
  {
    "url": "https://www.liepin.com/company-jobs/9322625/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0001"
  },
  {
    "url": "https://www.jnj.com/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.careers.jnj.com/en/",
    "status": "非招聘入口",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户改为强生职位搜索页 https://www.careers.jnj.com/en/jobs/?search=&country=&origin=global"
  },
  {
    "url": "https://www.careers.jnj.com/en/jobs/?search=&country=&origin=global",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认强生全球职位搜索。jnj.com.cn 的加入我们链接不用。Workday 原地址用户确认为正确地址，保留。"
  }
]
```

### 费森尤斯 `C0002`
- 相关主体：费森尤斯医疗（Fresenius Medical Care）｜费森尤斯医疗投资（中国）有限公司
- 全球：https://jobs.freseniusmedicalcare.com/jobs
- 不扫与筛选：有历史入口与其他单位共用
- 备注：待核：同简称：费森尤斯
- 别名：费森尤斯医疗投资（中国）有限公司；费森尤斯；费森尤斯医疗 Fresenius Medical Care
- 原编号：U0003
- 来源：医疗相关；approved_27
- 来源编号：医疗相关:122；scope-180.csv:156
- 来源公司编号：16838
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://jobs.freseniusmedicalcare.com/jobs",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "费森尤斯医疗全球职位搜索，标题为 Job Search | Fresenius Medical Care，有 Search Jobs。本次摘录未见中国职位行，也未单列费森尤斯医疗投资（中国）有限公司。不用于费森尤斯卡比。"
  }
]
```

### 瓦里安 `C0005`
- 相关主体：瓦里安 Varian
- 全球：https://careers.siemens-healthineers.com/global/en
- 不扫与筛选：有历史入口与其他单位共用
- 别名：西门子医疗系统有限公司；Siemens Healthineers 西门子医疗；西门子医疗 Siemens Healthineers
- 原编号：U0010
- 来源：医疗相关；approved_27
- 来源编号：医疗相关:149；scope-180.csv:143
- 来源公司编号：1716
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://careers.siemens-healthineers.com/global/en",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "西门子医疗全球职位搜索，标题为 Search Jobs | Siemens Healthineers。本次未见瓦里安或中国职位行。与西门子医疗共用，不单列瓦里安。"
  }
]
```

### 丹纳赫 `C0009`
- 相关主体：丹纳赫｜贝克曼库尔特 Beckman Coulter；丹纳赫｜徕卡 Leica；丹纳赫｜Cytiva 思拓凡｜Cytiva（思拓凡）；丹纳赫（上海）企业管理有限公司
- 全球：https://jobs.danaher.com/global/en/search-results；https://danaher.wd1.myworkdayjobs.com/en-US/DanaherJobs
- 候选入口：https://jobs.danaher.com/global/en
- 公司主页：https://www.danaher.com.cn/
- 猎聘公司页：https://m.liepin.com/company/8506529/
- 不扫与筛选：Phenom；中国可用 qcountry=China；Moka 申请页不是列表源；与 Workday 并行时官网深链用 jobs.danaher.com；该入口是全球列表，按中国筛选并各业务线核查；有历史入口与其他单位共用
- 备注：官网：集团共用入口线索；需按本业务线筛选；官网：基线可信域/租户路径；列表待查
- 别名：丹纳赫（上海）企业管理有限公司；Danaher 丹纳赫；丹纳赫；Cytiva（思拓凡）；思拓凡
- 原编号：U0015；U0016；U0017；U0018
- 来源：医疗相关；companies_md_foreign；JD基线
- 来源编号：医疗相关:157；scope-180.csv:21；在招全表:38；在招全表:39；医疗相关:206；在招全表:21；在招全表:22；在招全表:65；在招全表:82；已确认下架:31；已确认下架:32；已确认下架:33；已确认下架:34
- 来源公司编号：456；32651
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：Danaher

```json
[
  {
    "url": "https://jobs.danaher.com/global/en",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "Danaher Corporation 全球招聘首页，Start your search 下有生命科学、诊断、生物技术及集团职能四个岗位搜索链接；本页未见职位行，未核实中国区或各子公司岗位。"
  },
  {
    "url": "https://jobs.danaher.com/global/en/search-results",
    "bucket": "official_global_urls",
    "status": "页面可读·归属或列表待核",
    "source": "公开页面直访复核",
    "note": "标题为 Search Danaher Jobs，页脚为 Danaher Corporation，路径属全球站。正文仅见未替换的搜索条件占位符及指回本页的 Search All Jobs；不能据此判定无职位，也未核实中国区或各子公司岗位。",
    "observed_on": "2026-12-23"
  },
  {
    "url": "https://m.liepin.com/company/8506529/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0015"
  },
  {
    "url": "https://danaher.wd1.myworkdayjobs.com/en-US/DanaherJobs",
    "bucket": "official_global_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "Workday 返回 HTTP 200，元描述写有 Danaher 及其全球业务，但无可提取正文、导航或职位行；未核实招聘覆盖范围、中国区岗位或各子公司。"
  },
  {
    "url": "https://www.danaher.com.cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  }
]
```

### 通用电气医疗 `C0010`
- 相关主体：GE HealthCare｜医疗影像软件；GE HealthCare｜临床平台；通用电气医疗投资（中国）有限公司
- 全球：https://gehc.wd5.myworkdayjobs.com/GEHC_ExternalSite
- 公司主页：https://www.gehealthcare.cn/
- 猎聘公司页：https://www.liepin.com/company/167530/
- 不扫与筛选：有历史入口与其他单位共用
- 备注：官网：集团共用入口线索；需按本业务线筛选；待核：同简称：ge通用电气医疗；官网：基线可信域/租户路径；列表待查
- 别名：通用电气医疗集团；通用电气医疗；通用电气医疗投资（中国）有限公司；GE通用电气医疗；GE HealthCare
- 原编号：U0019；U0020；U0025
- 来源：医疗相关；companies_md_foreign；JD基线
- 来源编号：医疗相关:178；医疗相关:371；scope-180.csv:24；在招全表:35；在招全表:37；已确认下架:25
- 来源公司编号：38055；995
- 官网状态：访问异常·待复核
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：GE HealthCare

```json
[
  {
    "url": "https://gehc.wd5.myworkdayjobs.com/GEHC_ExternalSite",
    "bucket": "official_global_urls",
    "status": "本次访问受限",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 429，页面为“Security Check”，要求启用 JavaScript 和 cookies。未见 GE HealthCare 招聘正文，无法核实具体业务线、中国主体、职位或地域。"
  },
  {
    "url": "https://www.liepin.com/company/167530/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0019"
  },
  {
    "url": "https://www.gehealthcare.cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  }
]
```

### 费森尤斯卡比 `C0012`
- 相关主体：费森尤斯卡比｜费森尤斯卡比（中国）投资有限公司；费森尤斯卡比华瑞制药有限公司
- 全球：https://careers.fresenius.com/job-search
- 候选入口：https://www.fresenius-kabi.com/us/careers
- 不扫与筛选：有历史入口与其他单位共用
- 别名：费森尤斯卡比（中国）投资有限公司；华瑞制药
- 原编号：U0024；U0309
- 来源：医疗相关
- 来源编号：医疗相关:265；医疗相关:316
- 来源公司编号：17477；5856
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.fresenius-kabi.com/us/careers",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "费森尤斯卡比职业页。打开后是美国站，标题为 Start Your Career at Fresenius Kabi，并提示可按地点切到 Fresenius Kabi China。本次未打开中国站，未见中国职位行。与华瑞制药共用，不用于费森尤斯医疗。"
  },
  {
    "url": "https://www.fresenius-kabi.com/us/careers",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "费森尤斯卡比职业页。打开后是美国站，标题为 Start Your Career at Fresenius Kabi，并提示可按地点切到 Fresenius Kabi China。本次未打开中国站，未见中国职位行，未单列华瑞制药。"
  },
  {
    "url": "https://careers.fresenius.com/job-search",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认用此职位搜索替代打不开的 fresenius-kabi.com.cn。"
  }
]
```

### 医科达 `C0020`
- 相关主体：医科达（上海）医疗器械有限公司
- 全球：https://www.elekta.com/company/careers/
- 别名：Elekta；医科达 Elekta
- 原编号：U0070
- 来源：医疗相关；approved_27
- 来源编号：医疗相关:47；scope-180.csv:147
- 来源公司编号：38938
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.elekta.com/company/careers/",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "医科达全球职业页，标题为 Global Careers | View Open Job Positions & Apply。本次摘录未见职位行或中国地点，未单列医科达（上海）医疗器械有限公司。"
  }
]
```

### 瑞孚迪 `C0021`
- 相关主体：瑞孚迪生物医学（上海）有限公司
- 全球：https://jobs.revvity.com/
- 别名：瑞孚迪；瑞孚迪 Revvity
- 原编号：U0075
- 来源：医疗相关；approved_27
- 来源编号：医疗相关:52；scope-180.csv:161
- 来源公司编号：38745
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://jobs.revvity.com/",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "瑞孚迪招聘站，标题为 Working at Revvity，并有冒充招聘的警示。本次未见职位行或中国地点。"
  }
]
```

### Avantor `C0022`
- 相关主体：艾万拓公司
- 全球：https://careers.avantorsciences.com/
- 别名：Avantor
- 原编号：U0080
- 来源：医疗相关
- 来源编号：医疗相关:57
- 来源公司编号：38021
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://careers.avantorsciences.com/",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "艾万拓招聘站，标题为 Careers at Avantor | Avantor Jobs。本次未见职位行或中国地点。"
  }
]
```

### 因美纳 `C0023`
- 相关主体：因美纳（中国）科学器材有限公司
- 全球：https://www.illumina.com/company/careers.html
- 别名：因美纳；因美纳 Illumina
- 原编号：U0086
- 来源：医疗相关；approved_27
- 来源编号：医疗相关:63；scope-180.csv:165
- 来源公司编号：38143
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.illumina.com/company/careers.html",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "因美纳职业页，标题为 Careers | Biotech and genomics job opportunities，页内有 Search Jobs。本次未见中国职位行，未单列因美纳（中国）科学器材有限公司。"
  }
]
```

### 富启睿 `C0025`
- 相关主体：富启睿医药研发(北京)有限公司
- 全球：https://careers.fortrea.com/us/en
- 别名：富启睿；富启睿医药研发（北京）有限公司；COVANC 富启睿医药
- 原编号：U0096
- 来源：医疗相关
- 来源编号：医疗相关:74；医疗相关:260
- 来源公司编号：37555；18137
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://careers.fortrea.com/us/en",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "富启睿招聘站打开为美国英文页，标题为 Careers at Fortrea，有 Search results。本次未见中国职位行，未单列富启睿医药研发(北京)有限公司。"
  }
]
```

### 卡尔蔡司 `C0030`
- 相关主体：卡尔蔡司(上海)管理有限公司
- 全球：https://www.zeiss.com/career/en/job-search.html
- 不扫与筛选：有历史入口与其他单位共用
- 别名：Zeiss 卡尔蔡司；蔡司医疗 ZEISS Medical Technology
- 原编号：U0114
- 来源：医疗相关；approved_27
- 来源编号：医疗相关:92；scope-180.csv:148
- 来源公司编号：27934
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.zeiss.com/career/en/job-search.html",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "ZEISS 全球职位搜索页，标题为 Job search at ZEISS。本次未见职位行或中国地点，未单列卡尔蔡司(上海)管理有限公司。"
  }
]
```

### 波士顿科学 `C0031`
- 相关主体：波科国际医疗贸易（上海）有限公司；波士顿科学医疗技术（上海）有限公司；波士顿科学医疗科技（上海）有限公司
- 全球：https://jobs.bostonscientific.com/search
- 不扫与筛选：有历史入口与其他单位共用
- 备注：待核：多主体：波士顿科学
- 别名：BSC 波科；波科国际医疗贸易(上海)有限公司；波科；波士顿科学 Boston Scientific（波科）；Bostonscientific波士顿科学
- 原编号：U0115；U0222；U0294
- 来源：医疗相关；approved_27
- 来源编号：医疗相关:93；医疗相关:238；scope-180.csv:149；医疗相关:214；医疗相关:301
- 来源公司编号：23775；24467；29098；7171
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://jobs.bostonscientific.com/search",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "Boston Scientific 全球职位搜索页。本次正文主要是 Cookie 提示，未见职位行或中国地点。与 U0222、U0294 共用，未单列波科国际医疗贸易（上海）有限公司。"
  },
  {
    "url": "https://jobs.bostonscientific.com/search",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "Boston Scientific 全球职位搜索页。本次正文主要是 Cookie 提示，未见职位行或中国地点。未单列上海两家法人。"
  }
]
```

### 安捷伦 `C0033`
- 相关主体：安捷伦科技（中国）有限公司
- 全球：https://careers.agilent.com/
- 别名：安捷伦；安捷伦 Agilent
- 原编号：U0120
- 来源：医疗相关；approved_27
- 来源编号：医疗相关:98；scope-180.csv:159
- 来源公司编号：24241
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://careers.agilent.com/",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "安捷伦招聘站，有 Search Grad & Student Jobs 和 Search Experienced Jobs。本次未见职位行或中国地点，未单列安捷伦科技（中国）有限公司。"
  }
]
```

### Haleon `C0041`
- 相关主体：赫力昂（中国）有限公司；赫力昂（苏州）制药有限公司
- 全球：https://careers.haleon.com/careers
- 不扫与筛选：有历史入口与其他单位共用
- 别名：Haleon 赫力昂中国；Haleon 赫力昂
- 原编号：U0141；U0270
- 来源：医疗相关
- 来源编号：医疗相关:120；医疗相关:274
- 来源公司编号：16843；16151
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://careers.haleon.com/careers",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "赫力昂招聘站，标题为 Careers at Haleon。本次未见职位行或中国地点。与赫力昂（苏州）共用，未单列赫力昂（中国）有限公司。"
  },
  {
    "url": "https://careers.haleon.com/careers",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "赫力昂招聘站，标题为 Careers at Haleon。本次未见职位行或中国地点。与赫力昂（中国）共用，未单列苏州制药公司。"
  }
]
```

### 碧迪 `C0043`
- 相关主体：碧迪医疗器械（上海）有限公司；碧迪医疗器械有限公司
- 全球：https://jobs.bd.com/en
- 不扫与筛选：有历史入口与其他单位共用
- 备注：待核：多主体：碧迪
- 别名：Bdchvpn碧迪；碧迪 BD
- 原编号：U0144；U0275
- 来源：医疗相关；approved_27
- 来源编号：医疗相关:124；scope-180.csv:145；医疗相关:279
- 来源公司编号：16444；15344
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://jobs.bd.com/en",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "碧迪全球招聘页，标题为 Careers at BD，有 Search Jobs、Job Alerts 和语言切换。本次未见职位行或中国地点，未单列上海或碧迪医疗器械有限公司。"
  }
]
```

### 士卓曼 `C0046`
- 相关主体：士卓曼（北京）医疗器械贸易有限公司
- 全球：https://careers.straumann.com/global/en
- 别名：士卓曼 Straumann
- 原编号：U0148
- 来源：医疗相关；approved_27
- 来源编号：医疗相关:128；scope-180.csv:158
- 来源公司编号：16505
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://careers.straumann.com/global/en",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "士卓曼全球招聘站，标题为 Careers at Straumann Group。本次未见职位行或中国地点，未单列士卓曼（北京）医疗器械贸易有限公司。"
  }
]
```

### Amgen安进 `C0048`
- 相关主体：安进生物医药（上海）有限公司
- 全球：https://careers.amgen.com/en/search-jobs
- 不扫与筛选：有历史入口与其他单位共用
- 别名：Amgen安进；安进 Amgen
- 原编号：U0150
- 来源：医疗相关；image_added_11
- 来源编号：医疗相关:130；scope-180.csv:180
- 来源公司编号：16842
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://careers.amgen.com/en/search-jobs",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "Amgen 全球职位搜索，标题为 Search our Job Opportunities at Amgen。本次未见中国职位行，未单列安进生物医药（上海）有限公司。"
  }
]
```

### 武田 `C0049`
- 相关主体：武田（中国）投资有限公司
- 全球：https://takeda.wd502.myworkdayjobs.com/en-US/External；https://jobs.takeda.com/
- 公司主页：https://www.takeda.com.cn/
- 备注：官网：基线可信域/租户路径；列表待查
- 别名：Takeda 武田；武田；武田（中国）投资有限公司
- 原编号：U0151
- 来源：医疗相关；companies_md_foreign；JD基线
- 来源编号：医疗相关:131；scope-180.csv:12；在招全表:15；在招全表:16；在招全表:58；在招全表:63；已确认下架:44
- 来源公司编号：16424
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索
- 归类提示：外企
- 品牌：Takeda

```json
[
  {
    "url": "https://takeda.wd502.myworkdayjobs.com/en-US/External",
    "bucket": "official_global_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "Workday 返回 HTTP 200，元描述写有 Takeda 及其全球业务，但无可提取正文、导航或职位行；未核实招聘覆盖范围或武田（中国）岗位。"
  },
  {
    "url": "https://www.takeda.com.cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company-jobs/9700448/",
    "status": "主体不符·移出扫描入口",
    "observed_on": "2026-12-23",
    "source": "https://www.liepin.com/company-jobs/9700448/",
    "note": "标题和抬头明确为武田(中国)国际贸易有限公司，不能用于武田（中国）投资有限公司。"
  },
  {
    "url": "https://jobs.takeda.com/",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "武田招聘站，标题为 Working at Takeda Pharmaceutical，有 Search Jobs。本次未见职位行。与已有 Workday 并存。"
  }
]
```

### Galderma科医国际 `C0050`
- 相关主体：科医国际贸易（上海）有限公司
- 全球：https://galderma.wd3.myworkdayjobs.com/External
- 公司主页：https://www.restylane.com.cn/
- 猎聘公司页：https://www.liepin.com/company-jobs/9389777/
- 别名：Galderma科医国际；科医国际贸易（上海）有限公司
- 原编号：U0152
- 来源：医疗相关；companies_md_foreign
- 来源编号：医疗相关:132；scope-180.csv:11
- 来源公司编号：16402
- 官网状态：访问异常·待复核
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：Galderma

```json
[
  {
    "url": "https://www.restylane.com.cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company-jobs/9389777/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0152"
  },
  {
    "url": "https://galderma.wd3.myworkdayjobs.com/External",
    "bucket": "official_global_urls",
    "status": "本次访问受限",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 429，Security Check 要求启用 JavaScript 和 Cookie；未见公司名，无法核实科医国际归属、招聘入口或地域。"
  }
]
```

### 美敦力 `C0057`
- 相关主体：美敦力（上海）管理有限公司；美敦力（上海）有限公司
- 全球：https://medtronic.wd1.myworkdayjobs.com/en-US/MedtronicCareers
- 公司主页：https://www.medtronic.com/cn-zh/index.html
- 猎聘公司页：https://www.liepin.com/company/7856982/
- 不扫与筛选：有历史入口与其他单位共用
- 备注：待核：美敦力沪两主体；官网：基线可信域/租户路径；列表待查
- 别名：Medtronic 美敦力；美敦力；美敦力（上海）管理有限公司
- 原编号：U0165；U0282
- 来源：医疗相关；companies_md_foreign；JD基线
- 来源编号：医疗相关:150；scope-180.csv:19；在招全表:36；在招全表:76；医疗相关:288
- 来源公司编号：2127；14695
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：Medtronic

```json
[
  {
    "url": "https://www.medtronic.com/cn-zh/index.html",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company/7856982/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0165"
  },
  {
    "url": "https://medtronic.wd1.myworkdayjobs.com/en-US/MedtronicCareers",
    "bucket": "official_global_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 200；可读内容仅为提到全球医疗科技业务及团队的描述元数据。HTML 无可见正文，不能核实招聘导航、职位行或实际招聘范围。"
  },
  {
    "url": "https://medtronic.wd1.myworkdayjobs.com/en-US/MedtronicCareers",
    "bucket": "official_global_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "美敦力 Workday 外部站返回 HTTP 200，HTML 几乎无正文，未见职位行。与 U0165 同一入口，未单列美敦力（上海）有限公司。"
  }
]
```

### 爱齐 `C0064`
- 相关主体：爱齐（上海）商贸有限公司
- 全球：https://jobs.aligntech.com/
- 别名：爱齐；爱齐 Align Technology
- 原编号：U0175
- 来源：医疗相关；approved_27
- 来源编号：医疗相关:163；scope-180.csv:157
- 来源公司编号：41471
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://jobs.aligntech.com/",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "爱齐招聘站，标题为 Jobs at Align Technology。本次未见职位行或中国地点，未单列爱齐（上海）商贸有限公司。"
  }
]
```

### 卫材药业 `C0070`
- 相关主体：卫材（中国）药业有限公司
- 全球：https://careers.eisai.com/us/en
- 别名：卫材药业；卫材 Eisai
- 原编号：U0264
- 来源：医疗相关；image_added_11
- 来源编号：医疗相关:266；scope-180.csv:174
- 来源公司编号：17473
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://careers.eisai.com/us/en",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "卫材招聘站打开为美国英文页，标题为 Career Opportunities at EISAI。本次未见中国职位行，未单列卫材（中国）药业有限公司。"
  }
]
```

### 勃林格殷格翰 `C0080`
- 相关主体：上海勃林格殷格翰药业有限公司
- 全球：https://jobs.boehringer-ingelheim.com/china
- 候选入口：https://jobs.boehringer-ingelheim.com/
- 不扫与筛选：有历史入口与其他单位共用
- 备注：待核：同简称：勃林格殷格翰
- 别名：勃林格殷格翰
- 原编号：U0330
- 来源：医疗相关
- 来源编号：医疗相关:338
- 来源公司编号：4504
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://jobs.boehringer-ingelheim.com/",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "标题为 Boehringer Ingelheim Careers。正文被样式隐藏，本次未见职位行或中国地点，未单列本法人。"
  },
  {
    "url": "https://jobs.boehringer-ingelheim.com/china",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "勃林格殷格翰全球招聘站的中国路径，标题为 Explore Job Opportunities。正文被样式隐藏，本次未见职位行。"
  }
]
```

### 杰特贝林 `C0084`
- 相关主体：杰特贝林
- 全球：https://jobs.csl.com/en/jobs
- 别名：杰特贝林 CSL Behring
- 原编号：U0366
- 来源：医疗相关；approved_27
- 来源编号：医疗相关:379；scope-180.csv:167
- 来源公司编号：37556
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://jobs.csl.com/en/jobs",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "CSL 职位页，标题为 CSL Careers，并列出 CSL Behring、CSL Plasma、CSL Seqirus、CSL Vifor。本次未见中国职位行，未单列杰特贝林。"
  }
]
```

### 渤健生物科技（上海）有限公司 `C0207`
- 相关主体：渤健生物科技（上海）有限公司
- 全球：https://biibhr.wd3.myworkdayjobs.com/en-US/external
- 原编号：U0132
- 来源：医疗相关
- 来源编号：医疗相关:110
- 来源公司编号：18138
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://biibhr.wd3.myworkdayjobs.com/en-US/external",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认渤健 Workday 外部职位板。careers.biogen.com 证书协议不匹配。"
  }
]
```

### 瑞迪博士 `C0487`
- 相关主体：瑞迪博士（本次未核实中国法人全称）
- 全球：https://careers.drreddys.com/jobs
- 不扫与筛选：用户确认瑞迪博士职位页。drreddys.com/careers 是 404。本次未核实中国法人全称。
- 备注：北京外资药企名单。用户手工确认招聘地址。
- 别名：瑞迪博士；Dr. Reddy's
- 来源：北京外资药企名单
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://careers.drreddys.com/jobs",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认瑞迪博士职位页。drreddys.com/careers 是 404。本次未核实中国法人全称。"
  }
]
```

### 迈优力 `C0488`
- 相关主体：迈优力（本次未核实中国法人全称）
- 全球：https://career.mayoly.com/offers
- 不扫与筛选：用户确认迈优力职位页。mayoly.com/en/careers 页面不存在。本次未核实中国法人全称。
- 备注：北京外资药企名单。用户手工确认招聘地址。
- 别名：迈优力；MAYOLY
- 来源：北京外资药企名单
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://career.mayoly.com/offers",
    "bucket": "official_global_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "用户手工确认 career-site-manual-check.xlsx",
    "note": "用户确认迈优力职位页。mayoly.com/en/careers 页面不存在。本次未核实中国法人全称。"
  }
]
```

## 只有候选入口

### 迈柯唯 `C0014`
- 相关主体：迈柯唯（上海）医疗设备有限公司
- 候选入口：https://www.getinge.com/int/company/careers
- 别名：迈柯唯；迈柯唯 Getinge／MAQUET
- 原编号：U0047
- 来源：医疗相关；approved_27
- 来源编号：医疗相关:24；scope-180.csv:154
- 来源公司编号：39927
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.getinge.com/int/company/careers",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "迈柯唯全球职业页，标题为 Careers at Getinge。本次未见职位行或中国地点，未单列迈柯唯（上海）医疗设备有限公司。"
  }
]
```

### Specsavers `C0015`
- 相关主体：Specsavers Procurement Limited
- 候选入口：https://careers.specsavers.com/
- 公司主页：https://join.specsavers.com/
- 别名：Specsavers
- 原编号：U0049
- 来源：医疗相关
- 来源编号：医疗相关:26
- 来源公司编号：40665
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://careers.specsavers.com/",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题为 Careers at Specsavers，可见 Search by Keyword、Search by Location 和 Join Specsavers。未见职位行，未明确覆盖中国或全球，也未单列 Specsavers Procurement Limited。"
  },
  {
    "url": "https://join.specsavers.com/",
    "bucket": "corporate_website_urls",
    "status": "历史官网线索·待核",
    "observed_on": "2026-12-22",
    "source": "2026-12-22/full-rescan/evidence-194725/unit-coverage.jsonl:U0049"
  }
]
```

### 国际SOS `C0016`
- 相关主体：国际SOS（中国）有限公司
- 候选入口：https://www.internationalsos.com/careers
- 别名：国际SOS
- 原编号：U0054
- 来源：医疗相关
- 来源编号：医疗相关:31
- 来源公司编号：39431
- 官网状态：有候选入口·待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.internationalsos.com/careers",
    "bucket": "official_candidate_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "国际 SOS 职业页，标题为 Career Opportunities。页面要求启用 JavaScript，本次未见职位列表。页内有中国区服务电话，不能据此确认中国社招职位。"
  }
]
```

### 博士伦 `C0017`
- 相关主体：博士伦（上海）贸易有限公司
- 候选入口：https://www.bausch.com/careers/
- 别名：博士伦
- 原编号：U0057
- 来源：医疗相关
- 来源编号：医疗相关:34
- 来源公司编号：39571
- 官网状态：有候选入口·待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.bausch.com/careers/",
    "bucket": "official_candidate_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "博士伦集团职业页。正文大量为样式，可见 career、job 和 China 字样，本次未见职位行，未单列博士伦（上海）贸易有限公司。"
  }
]
```

### 瑞斯迈 `C0024`
- 相关主体：瑞斯迈医疗设备有限公司
- 候选入口：https://careers.resmed.com/
- 别名：瑞斯迈 ResMed
- 原编号：U0087
- 来源：医疗相关；approved_27
- 来源编号：医疗相关:64；scope-180.csv:151
- 来源公司编号：37988
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://careers.resmed.com/",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "瑞斯迈招聘页，标题为 Careers at Resmed。本次未见职位行或中国地点。"
  }
]
```

### 西格弗里德 `C0026`
- 相关主体：瑞士西格弗里德控股有限公司
- 候选入口：https://www.siegfried.ch/careers/
- 别名：Siegfried Holding AG
- 原编号：U0097
- 来源：医疗相关
- 来源编号：医疗相关:75
- 来源公司编号：37815
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.siegfried.ch/careers/",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "西格弗里德职业页，标题为 Career opportunities at a globally leading CDMO。本次未见职位行或中国地点，未单列瑞士西格弗里德控股有限公司。"
  }
]
```

### 益普生 `C0027`
- 相关主体：益普生 (上海) 医药科技有限公司；益普生（天津）制药有限公司
- 候选入口：https://www.ipsen.com/careers/
- 不扫与筛选：有历史入口与其他单位共用
- 备注：待核：多主体：益普生
- 别名：益普生；益普生 Ipsen；博福-益普生
- 原编号：U0098；U0247
- 来源：医疗相关；image_added_11
- 来源编号：医疗相关:76；scope-180.csv:176；医疗相关:241
- 来源公司编号：37580；24405
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.ipsen.com/careers/",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "益普生全球职业页，标题为 Explore Careers at Ipsen。本次未见职位行或中国地点。与益普生（天津）共用，未单列上海主体。"
  },
  {
    "url": "https://www.ipsen.com/careers/",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "益普生全球职业页，标题为 Explore Careers at Ipsen。本次未见职位行或中国地点。与益普生（上海）共用，未单列天津主体。"
  }
]
```

### 施乐辉 `C0029`
- 相关主体：施乐辉医用产品国际贸易(上海)有限公司
- 候选入口：https://www.smith-nephew.com/en/careers
- 别名：施乐辉
- 原编号：U0107
- 来源：医疗相关
- 来源编号：医疗相关:85
- 来源公司编号：37852
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.smith-nephew.com/en/careers",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "施乐辉全球职业页，标题为 Careers | Smith+Nephew。地区列表含 China (Chinese)。本次“job”只出现在招聘诈骗提示中，未见职位行，未单列施乐辉医用产品国际贸易(上海)有限公司。"
  }
]
```

### 史赛克 `C0032`
- 相关主体：史赛克（北京）医疗器械有限公司
- 候选入口：https://careers.stryker.com/jobs?filter%5Bcountry%5D%5B0%5D=China
- 公司主页：https://www.stryker.com/
- 猎聘公司页：https://www.liepin.com/company-jobs/12271637/
- 别名：Stryker 史赛克；史赛克(北京)医疗器械有限公司；史赛克；史赛克（北京）医疗器械有限公司
- 原编号：U0116
- 来源：医疗相关；companies_md_foreign
- 来源编号：医疗相关:94；医疗相关:258；scope-180.csv:20
- 来源公司编号：23824；18475
- 官网状态：有已核实入口
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：Stryker

```json
[
  {
    "url": "https://careers.stryker.com/jobs?filter%5Bcountry%5D%5B0%5D=China",
    "bucket": "official_candidate_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "Stryker Careers 的 All jobs 页面显示 China 筛选已生效，页面标为 Showing 1-10 of 18 jobs；可见 Compliance Manager_Shanghai、北京 Endo 业务岗位及苏州工程岗位。为集团中国区列表，未核实单条职位的签约法人。"
  },
  {
    "url": "https://www.stryker.com/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company-jobs/12271637/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0116"
  }
]
```

### 赛纽仕 `C0038`
- 相关主体：赛纽仕医药咨询（上海）有限公司
- 候选入口：https://www.syneoshealth.com/clinical-corporate-careers
- 公司主页：https://www.syneoshealth.com/
- 猎聘公司页：https://www.liepin.com/company-jobs/8189182/
- 备注：待核：赛纽仕沪京
- 别名：Syneos Health赛纽仕医药；赛纽仕医药咨询（上海）有限公司
- 原编号：U0131
- 来源：医疗相关；companies_md_foreign
- 来源编号：医疗相关:109；医疗相关:213；scope-180.csv:29
- 来源公司编号：18663；29101
- 官网状态：访问异常·待复核
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：Syneos Health

```json
[
  {
    "url": "https://www.syneoshealth.com/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company-jobs/8189182/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0131"
  },
  {
    "url": "https://www.syneoshealth.com/clinical-corporate-careers",
    "bucket": "official_candidate_urls",
    "status": "本次访问受限",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 403，页面标题为 Just a moment...，提示需启用 JavaScript 和 Cookie 才能继续。未见招聘正文，无法核实主体、职位或地区。"
  }
]
```

### ICON `C0039`
- 相关主体：爱恩康临床医学研究（北京）有限公司
- 候选入口：https://careers.iconplc.com/jobs
- 公司主页：https://www.iconplc.com/
- 猎聘公司页：https://www.liepin.com/company/8178543/
- 别名：爱恩康临床医学研究（北京）有限公司
- 原编号：U0137
- 来源：医疗相关；companies_md_foreign
- 来源编号：医疗相关:116；scope-180.csv:28
- 来源公司编号：18136
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：ICON

```json
[
  {
    "url": "https://careers.iconplc.com/jobs",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "自动跳转至 ICON 的 Search our Job Opportunities；可见关键词、地点及职位类别筛选，以及 APAC、EMEA、LATAM、北美导航，确认是全球入口。抓取文本截断于筛选项，未见职位行，未核实北京法人或中国岗位。"
  },
  {
    "url": "https://www.iconplc.com/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company/8178543/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0137"
  }
]
```

### 爱德华 `C0040`
- 相关主体：爱德华（上海）医疗用品有限公司
- 候选入口：https://www.edwards.com/careers
- 原编号：U0139
- 来源：医疗相关
- 来源编号：医疗相关:118
- 来源公司编号：18135
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.edwards.com/careers",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "爱德华生命科学职业页，标题为 Careers | Edwards Lifesciences。本次未见职位行或中国地点，未单列爱德华（上海）医疗用品有限公司。"
  }
]
```

### BMS百时美施贵宝 `C0047`
- 相关主体：百时美施贵宝（中国）投资有限公司
- 候选入口：https://jobs.bms.com/careers
- 公司主页：https://www.bms.com.cn/
- 猎聘公司页：https://www.liepin.com/company-jobs/8302316/
- 别名：BMS百时美施贵宝；百时美施贵宝（中国）投资有限公司
- 原编号：U0149
- 来源：医疗相关；companies_md_foreign
- 来源编号：医疗相关:129；scope-180.csv:13
- 来源公司编号：16705
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：BMS

```json
[
  {
    "url": "https://jobs.bms.com/careers",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题含 Bristol Myers Squibb 和 Explore Open Jobs；返回的导航配置含 Career Areas、Student Opportunities 和简体中文等语言选项。工具截取的内容未见职位行，无法确认中国区岗位或具体用人法人。"
  },
  {
    "url": "https://www.bms.com.cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company-jobs/8302316/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0149"
  }
]
```

### 诺和诺德 `C0051`
- 相关主体：诺和诺德（中国）制药有限公司
- 候选入口：https://careers.novonordisk.com/
- 公司主页：https://www.novonordisk.com.cn/
- 猎聘公司页：https://m.liepin.com/company/8246813/
- 备注：官网：基线可信域/租户路径；列表待查
- 别名：Novo Nordisk 诺和诺德；诺和诺德；诺和诺德（中国）制药有限公司
- 原编号：U0154
- 来源：医疗相关；companies_md_foreign；JD基线
- 来源编号：医疗相关:135；scope-180.csv:16；在招全表:17；在招全表:144；在招全表:145
- 来源公司编号：4121
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：Novo Nordisk

```json
[
  {
    "url": "https://www.novonordisk.com.cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://m.liepin.com/company/8246813/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0154"
  },
  {
    "url": "https://careers.novonordisk.com/",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "Novo Nordisk A/S 多语言全球招聘门户，有 Search jobs、关键词和地点搜索，仍显示 Loading；简体中文为语言选项，未见中国法人或职位行。"
  }
]
```

### 康乐保 `C0053`
- 相关主体：康乐保（中国）医疗用品有限公司
- 候选入口：https://www.coloplast.com/careers/
- 别名：康乐保
- 原编号：U0156
- 来源：医疗相关
- 来源编号：医疗相关:137
- 来源公司编号：5269
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.coloplast.com/careers/",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "康乐保全球招聘页，标题为 Careers that make a difference，国家列表含 China。本次未见职位行，未单列康乐保（中国）医疗用品有限公司。"
  }
]
```

### Baxter百特 `C0059`
- 相关主体：百特（中国）投资有限公司
- 候选入口：https://jobs.baxter.com/en/search-jobs
- 公司主页：https://www.baxter.com.cn/
- 猎聘公司页：https://www.liepin.com/company-jobs/2501320/
- 别名：Baxter百特；百特（中国）投资有限公司
- 原编号：U0168
- 来源：医疗相关；companies_md_foreign
- 来源编号：医疗相关:155；scope-180.csv:25
- 来源公司编号：948
- 官网状态：有已核实入口
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：Baxter

```json
[
  {
    "url": "https://jobs.baxter.com/en/search-jobs",
    "bucket": "official_candidate_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "Baxter International 全球列表有多国筛选，首屏结果含 Field Service Engineer - Within M25（英国 Newbury）等职位行；未确认百特中国法人或大陆岗位。"
  },
  {
    "url": "https://www.baxter.com.cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company-jobs/2501320/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0168"
  }
]
```

### 登士柏西诺德 `C0065`
- 相关主体：DentsplySironaInc
- 候选入口：https://careers.dentsplysirona.com/
- 别名：DentsplySirona
- 原编号：U0182
- 来源：医疗相关
- 来源编号：医疗相关:170
- 来源公司编号：39327
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://careers.dentsplysirona.com/",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "登士柏西诺德招聘页，标题为 Dentsply Sirona Careers。正文被样式隐藏，本次主要看到 Cookie 提示，未见职位行。"
  }
]
```

### 博恩思 `C0066`
- 相关主体：成都博恩思医学机器人有限公司
- 候选入口：https://www.bornsrobot.com/careers.html
- 猎聘公司页：https://www.liepin.com/company-jobs/9796975/
- 别名：博恩思医学机器人；博恩思
- 原编号：U0191
- 来源：医疗相关；companies_md_domestic
- 来源编号：医疗相关:180；scope-180.csv:138
- 来源公司编号：37006
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：腔镜手术机器人

```json
[
  {
    "url": "https://www.bornsrobot.com/careers.html",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "页脚署名成都博恩思医学机器人有限公司。“社招职位”下有研发、营销、质量、法规等分类链接，数量显示“共#个职位”。未见具体职位或地点，全球业务介绍不能证明全球招聘。"
  },
  {
    "url": "https://www.liepin.com/company-jobs/9796975/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0191"
  }
]
```

### 飞利浦 `C0067`
- 相关主体：荷兰皇家飞利浦公司；飞利浦（中国）投资有限公司
- 候选入口：https://www.careers.philips.com/global/en/
- 不扫与筛选：有历史入口与其他单位共用
- 备注：待核：多主体：飞利浦医疗；官网：基线可信域/租户路径；列表待查
- 别名：飞利浦；飞利浦医疗 Philips；Philips飞利浦
- 原编号：U0196；U0361
- 来源：医疗相关；approved_27；JD基线
- 来源编号：医疗相关:186；scope-180.csv:144；在招全表:155；医疗相关:372
- 来源公司编号：36080；950
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.careers.philips.com/global/en/",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题为 Home | Philips Careers，页脚署名 Koninklijke Philips N.V.；全球英文首页可见 Find jobs 和 Search results 链接。本页无职位行，未确认中国区岗位。"
  },
  {
    "url": "https://www.careers.philips.com/global/en/",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "Philips 全球招聘首页，标题为 Philips Careers，有搜索入口。本次未见中国职位行。与 U0196 共用，未单列飞利浦（中国）投资有限公司。"
  }
]
```

### 奥林巴斯 `C0069`
- 相关主体：奥林巴斯（中国）有限公司
- 候选入口：https://www.olympus-global.com/recruit/
- 别名：奥林巴斯医疗 Olympus
- 原编号：U0246
- 来源：医疗相关；approved_27
- 来源编号：医疗相关:240；scope-180.csv:153
- 来源公司编号：23711
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索

```json
[
  {
    "url": "https://www.olympus-global.com/recruit/",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "奥林巴斯亚太招聘页，标题为 Career (Asia Pacific)。本次未见职位行，也未单列奥林巴斯（中国）有限公司。"
  }
]
```

### 佳能医疗 `C0071`
- 相关主体：佳能医疗系统(中国)有限公司
- 候选入口：http://www.canon-medical.com.cn/join/details.html
- 公司主页：http://www.canon-medical.com.cn/
- 猎聘公司页：https://www.liepin.com/company-jobs/8383473/
- 别名：佳能医疗系统（中国）有限公司；canon 佳能医疗系统
- 原编号：U0268
- 来源：医疗相关；companies_md_foreign
- 来源编号：医疗相关:270；医疗相关:287；scope-180.csv:23
- 来源公司编号：17591；14105
- 官网状态：有已核实入口
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：Canon Medical

```json
[
  {
    "url": "http://www.canon-medical.com.cn/join/details.html",
    "bucket": "official_candidate_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "页面标题和页脚均标明佳能医疗系统（中国）有限公司；‘招聘岗位列表’可见 AI 医学图像算法实习生、磁共振成像研究员、维修工程师等职位行，示例工作地点均为北京。"
  },
  {
    "url": "http://www.canon-medical.com.cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company-jobs/8383473/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0268"
  }
]
```

### 思路迪 `C0072`
- 相关主体：思路迪（北京）医药科技有限公司
- 候选入口：https://www.3d-medicines.com/jobs
- 公司主页：https://www.3d-medicines.com/
- 别名：思路迪
- 原编号：U0286
- 来源：医疗相关；companies_md_domestic
- 来源编号：医疗相关:292；scope-180.csv:130
- 来源公司编号：14907
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索
- 归类提示：内资
- 业务：肿瘤创新药（3D Medicines）

```json
[
  {
    "url": "https://www.3d-medicines.com/",
    "bucket": "corporate_website_urls",
    "status": "历史官网线索·待核",
    "observed_on": "2026-12-23",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0286"
  },
  {
    "url": "https://www.3d-medicines.com/jobs",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "思路迪医药招贤纳士页，标题含工作机会。正文主要是导航，本次未见职位行。"
  }
]
```

### 丽珠集团 `C0076`
- 相关主体：丽珠医药集团股份有限公司
- 候选入口：https://www.livzon.com.cn/Social.html
- 猎聘公司页：https://www.liepin.com/company-jobs/8671198/
- 别名：livzon 丽珠医药；丽珠集团
- 原编号：U0306
- 来源：医疗相关；companies_md_domestic
- 来源编号：医疗相关:313；scope-180.csv:87
- 来源公司编号：6444
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：化学药／生物药／中药

```json
[
  {
    "url": "https://www.livzon.com.cn/Social.html",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题为“社会招聘-丽珠医药集团股份有限公司”。集团总部、上海丽珠、丽珠宁夏制药等国内单位分别提供“查看职位”链接；本页未见具体岗位行或工作地点。"
  },
  {
    "url": "https://www.liepin.com/company-jobs/8671198/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0306"
  }
]
```

### 康龙化成 `C0078`
- 相关主体：康龙化成（北京）新药技术股份有限公司
- 候选入口：https://www.pharmaron.cn/careers
- 猎聘公司页：https://m.liepin.com/company/7894087/
- 别名：康龙化成
- 原编号：U0321
- 来源：医疗相关；companies_md_domestic；JD基线
- 来源编号：医疗相关:328；scope-180.csv:92；在招全表:123
- 来源公司编号：5062
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：一体化 CXO

```json
[
  {
    "url": "https://m.liepin.com/company/7894087/",
    "bucket": "liepin_company_urls",
    "status": "历史页面可读·待核",
    "observed_on": "2026-12-23",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0321"
  },
  {
    "url": "https://www.pharmaron.cn/careers",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "康龙化成／Pharmaron‘加入我们’页有‘在招岗位’导航，明确提供中国、英国和美国入口；中国入口指向 Moka 校招路径。本页未见职位行，未核实中国社招覆盖。"
  }
]
```

### Veeva `C0085`
- 相关主体：Veeva Systems
- 候选入口：https://careers.veeva.com/；https://careers.veeva.com/job-search-results/
- 公司主页：https://www.veeva.com/cn/
- 猎聘公司页：https://www.liepin.com/company-jobs/8062928/
- 备注：官网：基线可信域/租户路径；列表待查
- 别名：Veeva；Veeva Systems
- 原编号：U0408
- 来源：companies_md_foreign；JD基线
- 来源编号：scope-180.csv:31；在招全表:4；在招全表:5；在招全表:50；在招全表:51；在招全表:52；在招全表:89；在招全表:90；在招全表:105；在招全表:112；在招全表:128；在招全表:134；在招全表:142；在招全表:143；已确认下架:13；已确认下架:29；已确认下架:30
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有已核实入口
- 归类提示：外企
- 品牌：Veeva

```json
[
  {
    "url": "https://careers.veeva.com/",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "页面标明 Veeva Careers，页脚为 Veeva Systems Inc.；有 Search Jobs 和 Regions 导航，列出 China、美国、欧洲等地区。可确认是含中国区入口的全球招聘首页，本页未见职位行。"
  },
  {
    "url": "https://careers.veeva.com/job-search-results/",
    "bucket": "official_candidate_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "可见 Veeva Careers、地区导航及关键词、团队、地点筛选，包含 China 导航和北京、成都、大连、上海地点。结果区同时出现 {{ filteredJobs.length }}、Loading more jobs 和无结果文案，未见实际职位行，不能确认动态结果或判定零职位。"
  },
  {
    "url": "https://www.veeva.com/cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company-jobs/8062928/",
    "bucket": "liepin_company_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "https://www.liepin.com/company/8062928/",
    "note": "简介明确Veeva Systems，企业全称为维我软件(上海)有限公司。成都筛选页 https://www.liepin.com/company-jobs/8062928/city-280020/ 已验证。"
  }
]
```

### Medidata `C0086`
- 相关主体：Medidata（达索系统）
- 候选入口：https://www.medidata.com/en/careers/job-search/
- 公司主页：https://www.medidata.com/cn/
- 猎聘公司页：https://www.liepin.com/company-jobs/10042369/
- 别名：Medidata（达索系统）
- 原编号：U0409
- 来源：companies_md_foreign
- 来源编号：scope-180.csv:32
- 官网状态：有已核实入口
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：Medidata

```json
[
  {
    "url": "https://www.medidata.com/en/careers/job-search/",
    "bucket": "official_candidate_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "Medidata Solutions 全球职位搜索页，可见 Senior Staff Systems Architect（纽约）及 Business Analyst（浦那）等职位行。地点筛选有北京、上海，另有达索系统招聘入口；本次未看到中国职位行。"
  },
  {
    "url": "https://www.medidata.com/cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company-jobs/10042369/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0409"
  }
]
```

### 甲骨文（生命科学） `C0087`
- 相关主体：Oracle 甲骨文（仅生命科学）
- 候选入口：https://www.oracle.com/cn/careers/
- 公司主页：https://www.oracle.com/cn/life-sciences/
- 猎聘公司页：https://www.liepin.com/company-jobs/2638985/
- 不扫与筛选：历史 Oracle 搜索页仅限美国，不将该链接回填为中国招聘入口
- 别名：甲骨文（生命科学）
- 原编号：U0410
- 来源：companies_md_foreign
- 来源编号：scope-180.csv:33
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：外企
- 品牌：Oracle Life Sciences

```json
[
  {
    "url": "https://www.oracle.com/cn/life-sciences/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://www.liepin.com/company-jobs/2638985/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0410"
  },
  {
    "url": "https://www.oracle.com/cn/careers/",
    "bucket": "official_candidate_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-29",
    "source": "公开页面直访复核",
    "note": "标题为 Oracle 中国职业机会和职位搜索。正文被样式隐藏，未见职位行。这是 Oracle 中国招聘导航，不是生命科学专属列表。"
  }
]
```

### Certara `C0088`
- 相关主体：Certara
- 候选入口：https://careers.certara.com/jobs?page=1&tags1=Software
- 公司主页：https://www.certara.com.cn/
- 别名：Certara
- 原编号：U0411
- 来源：companies_md_foreign
- 来源编号：scope-180.csv:34
- 官网状态：访问异常·待复核
- 猎聘状态：缺入口线索
- 归类提示：外企
- 品牌：Certara

```json
[
  {
    "url": "https://www.certara.com.cn/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  },
  {
    "url": "https://careers.certara.com/jobs?page=1&tags1=Software",
    "bucket": "official_candidate_urls",
    "status": "本次获取失败",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "直访请求 30000 毫秒超时，收到 0 字节。未取得页面，无法核实主体、Software 筛选结果或招聘地区。"
  }
]
```

### Clarivate `C0089`
- 相关主体：Clarivate（生命科学与医疗健康）
- 候选入口：https://careers.clarivate.com/life-sciences-and-healthcare
- 公司主页：https://clarivate.com/life-sciences-healthcare/zh/
- 猎聘公司页：https://m.liepin.com/company-jobs/9558654/city-060080/
- 不扫与筛选：现有猎聘线索含苏州城市筛选；不可据此推定覆盖成都、上海或北京
- 别名：Clarivate（生命科学与医疗健康）
- 原编号：U0412
- 来源：companies_md_foreign
- 来源编号：scope-180.csv:35
- 官网状态：有候选入口·待核
- 猎聘状态：有招聘入口·列表待核
- 归类提示：外企
- 品牌：Clarivate

```json
[
  {
    "url": "https://careers.clarivate.com/life-sciences-and-healthcare",
    "bucket": "official_candidate_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "可见 Clarivate 标识和 Life Sciences and Healthcare 团队介绍，文案提到全球团队，另有用于接收职位提醒的人才社区注册链接。未见职位列表或搜索入口，不能确认该业务线的中国区或全球岗位覆盖。"
  },
  {
    "url": "https://m.liepin.com/company-jobs/9558654/city-060080/",
    "bucket": "liepin_company_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "页头为科睿唯安信息服务(北京)有限公司，URL 限苏州；正文职位推荐含无关公司，未确认目标城市的企业职位列表。"
  },
  {
    "url": "https://clarivate.com/life-sciences-healthcare/zh/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  }
]
```

### Signant `C0090`
- 相关主体：Signant Health
- 候选入口：https://careers.signanthealth.com/
- 公司主页：https://www.signanthealth.com/
- 别名：Signant Health
- 原编号：U0413
- 来源：companies_md_foreign
- 来源编号：scope-180.csv:36
- 官网状态：有招聘入口·列表待核
- 猎聘状态：缺入口线索
- 归类提示：外企
- 品牌：Signant

```json
[
  {
    "url": "https://careers.signanthealth.com/",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题为“Signant Health Careers”，有“Current Opportunities”和“SEE ALL OPPORTUNITIES”招聘导航及“Our Global Locations”。本页未列职位或工作地点，无法确认中国招聘范围。"
  },
  {
    "url": "https://www.signanthealth.com/",
    "bucket": "corporate_website_urls",
    "status": "存量线索",
    "source": "上一版 companies.csv"
  }
]
```

### 先导科技／奥泰医疗 `C0092`
- 相关主体：先导科技集团；奥泰医疗
- 候选入口：http://www.alltechmed.com/hr/social-recruitment
- 猎聘公司页：https://www.liepin.com/company/3947988/
- 不扫与筛选：有历史入口与其他单位共用
- 别名：先导科技／奥泰医疗；先导科技集团（奥泰医疗基地）
- 原编号：U0417；U0418
- 来源：companies_md_domestic；JD基线
- 来源编号：scope-180.csv:41；在招全表:115
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：医学影像（MR 等）

```json
[
  {
    "url": "http://www.alltechmed.com/hr/social-recruitment",
    "bucket": "official_candidate_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题及页脚均为“奥泰医疗系统有限责任公司”，有社会招聘、校园招聘及职位搜索，工作地点可选“西南地区”，未见具体职位行。仅确认奥泰医疗入口，未见先导科技集团招聘归属证据。"
  },
  {
    "url": "https://www.liepin.com/company/3947988/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0417"
  },
  {
    "url": "http://www.alltechmed.com/hr/social-recruitment",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题及页脚均为“奥泰医疗系统有限责任公司”，有社会招聘、校园招聘及职位搜索，工作地点可选“西南地区”，未见具体职位行。仅确认奥泰医疗入口，未见先导科技集团招聘归属证据。"
  }
]
```

### 科大讯飞·讯飞医疗 `C0093`
- 相关主体：科大讯飞·讯飞医疗
- 候选入口：https://www.xunfeihealthcare.com/cht/join.html
- 猎聘公司页：https://www.liepin.com/company/4454894/
- 别名：科大讯飞·讯飞医疗（代招）；科大讯飞·讯飞医疗
- 原编号：U0419
- 来源：companies_md_domestic；JD基线
- 来源编号：scope-180.csv:42；在招全表:47；在招全表:49；在招全表:165
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：AI＋基层诊疗／公卫／互联网医疗

```json
[
  {
    "url": "https://www.xunfeihealthcare.com/cht/join.html",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题为“加入我们-讯飞医疗”，页脚署名讯飞医疗科技股份有限公司。“招聘信息”下有校园招聘、社会招聘、实习生招聘导航；文案称“面向全球”，未列具体职位或工作地点。"
  },
  {
    "url": "https://www.liepin.com/company/4454894/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0419"
  }
]
```

### 深睿医疗 `C0094`
- 相关主体：深睿医疗
- 候选入口：https://www.deepwise.com/opportunity
- 猎聘公司页：https://www.liepin.com/company/9162032/；https://www.liepin.com/company-jobs/9162032/
- 别名：深睿医疗
- 原编号：U0421
- 来源：companies_md_domestic；JD基线
- 来源编号：scope-180.csv:45；在招全表:117
- 官网状态：有已核实入口
- 猎聘状态：有已核实入口
- 归类提示：内资
- 业务：影像 AI／智慧医院方案

```json
[
  {
    "url": "https://www.deepwise.com/opportunity",
    "bucket": "official_candidate_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题为“深睿医疗”，有社会招聘和校园招聘栏目。职位表显示“深度/机器学习”（北京）、“销售主管”（上海），工作地区筛选还列出杭州。"
  },
  {
    "url": "https://www.liepin.com/company/9162032/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0421"
  },
  {
    "url": "https://www.liepin.com/company-jobs/9162032/",
    "bucket": "liepin_company_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "https://www.liepin.com/company/9162032/",
    "note": "北京深睿博联科技有限责任公司（深睿医疗）职位直链。成都、上海、北京、杭州公司分城列表均可读。"
  }
]
```

### 翔宇医疗 `C0095`
- 相关主体：翔宇医疗
- 候选入口：https://www.xyyl.com/jrwm.html
- 猎聘公司页：https://www.liepin.com/company/9956147/
- 别名：翔宇医疗
- 原编号：U0426
- 来源：companies_md_domestic；JD基线
- 来源编号：scope-180.csv:51；在招全表:84；在招全表:88
- 官网状态：有已核实入口
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：康复器械／数字化康复

```json
[
  {
    "url": "https://www.xyyl.com/jrwm.html",
    "bucket": "official_candidate_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "河南翔宇医疗设备股份有限公司“社会招聘”列出医学总监、嵌入式软件/硬件工程师、产品经理等职位及详情链接。页脚为河南安阳公司地址，职位行未标工作地点，无法确认全部招聘地区。"
  },
  {
    "url": "https://www.liepin.com/company/9956147/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0426"
  }
]
```

### 微创医疗 `C0096`
- 相关主体：微创医疗
- 候选入口：https://www.microport.com.cn/join/index.html
- 猎聘公司页：https://www.liepin.com/company/7955148/
- 备注：待核：微创医疗／微创神通
- 别名：微创医疗
- 原编号：U0429
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:54
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：介入／骨科／机器人等

```json
[
  {
    "url": "https://www.microport.com.cn/join/index.html",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "微创高端医疗器械集团中国站“招贤纳士”分别列出国内职位、国外职位及校招网申链接；可见内容未展示具体职位行。"
  },
  {
    "url": "https://www.liepin.com/company/7955148/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0429"
  }
]
```

### 鱼跃医疗 `C0097`
- 相关主体：鱼跃医疗
- 候选入口：https://www.yuwell.com/recruit
- 猎聘公司页：https://www.liepin.com/company/5667847/
- 别名：鱼跃医疗
- 原编号：U0430
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:55
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：家用／院用器械与健康设备

```json
[
  {
    "url": "https://www.yuwell.com/recruit",
    "bucket": "official_candidate_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 200，标题为 Yuwell Medical Official Website；HTML 无可见正文，未能核实招聘导航、职位列表或地区范围。"
  },
  {
    "url": "https://www.liepin.com/company/5667847/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0430"
  }
]
```

### 乐普医疗 `C0098`
- 相关主体：乐普医疗
- 候选入口：https://www.lepumedical.com/join_lepu.html
- 猎聘公司页：https://www.liepin.com/company/8178320/
- 别名：乐普医疗
- 原编号：U0431
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:56
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：心血管器械／数字医疗延伸

```json
[
  {
    "url": "https://www.lepumedical.com/join_lepu.html",
    "bucket": "official_candidate_urls",
    "status": "仅见历史职位·待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "“加入我们”页署名“乐普医疗 人力资源部”，可见“质量工程师”等北京职位。可见发布日期为2019年，含“2020年校园招聘”；仅确认历史职位表可读，不代表仍在招。"
  },
  {
    "url": "https://www.liepin.com/company/8178320/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0431"
  }
]
```

### 开立医疗 `C0099`
- 相关主体：开立医疗
- 候选入口：https://www.sonoscape.com.cn/career
- 猎聘公司页：https://www.liepin.com/company/8423362/
- 别名：开立医疗
- 原编号：U0432
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:57
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：超声等影像设备

```json
[
  {
    "url": "https://www.sonoscape.com.cn/career",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题为“加入开立-深圳开立生物医疗科技股份有限公司”，校园招聘、社会招聘分别链接至 Moka。本页未见职位行或工作地点，不能由公司名推定岗位在深圳。"
  },
  {
    "url": "https://www.liepin.com/company/8423362/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0432"
  }
]
```

### 行动医疗 `C0100`
- 相关主体：行动医疗 MEDACT
- 候选入口：https://www.medact.com.cn/zxns.html
- 猎聘公司页：https://www.liepin.com/company/12312635/
- 别名：行动医疗 MEDACT
- 原编号：U0435
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:60
- 官网状态：有已核实入口
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：神经介入器械

```json
[
  {
    "url": "https://www.medact.com.cn/zxns.html",
    "bucket": "official_candidate_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "四川行动医疗科技股份有限公司的‘招贤纳士’页，可见体系QA/体系工程师、研发技术工程师、研发技术项目经理等职位，以及简历投递表单。页面是中国公司中文招聘页，页脚为成都地址；可见职位行未标明各岗工作地。"
  },
  {
    "url": "https://www.liepin.com/company/12312635/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0435"
  }
]
```

### 卫宁健康 `C0101`
- 相关主体：卫宁健康
- 候选入口：https://www.winning.com.cn/recurit-social.html
- 猎聘公司页：https://m.liepin.com/company/8881991/
- 别名：卫宁健康
- 原编号：U0438
- 来源：companies_md_domestic；JD基线
- 来源编号：scope-180.csv:63；在招全表:131；在招全表:133；在招全表:141；在招全表:147；已确认下架:28
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：智慧医院／区域卫生／互联网医疗

```json
[
  {
    "url": "https://www.winning.com.cn/recurit-social.html",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "卫宁健康科技集团股份有限公司社招页有工作地点、类别及搜索模板；{{item.position}} 等占位符未解析，“暂无信息”不能证明空列表，地域不清。"
  },
  {
    "url": "https://m.liepin.com/company/8881991/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0438"
  }
]
```

### 平安好医生 `C0102`
- 相关主体：平安好医生
- 候选入口：https://talent.pingan.com/recruit
- 猎聘公司页：https://www.liepin.com/company/8369111/
- 别名：平安好医生
- 原编号：U0449
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:74
- 官网状态：访问异常·待复核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：互联网医疗平台

```json
[
  {
    "url": "https://www.liepin.com/company/8369111/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0449"
  },
  {
    "url": "https://talent.pingan.com/recruit",
    "bucket": "official_candidate_urls",
    "status": "本次获取失败",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "工具报告在 http://talent.pingan.com:12352/recruit/ 超时（30 秒，0 字节）；未能确认平安好医生归属、入口类型或地域。"
  }
]
```

### 微医 `C0103`
- 相关主体：微医
- 候选入口：https://baidupc.guahao.com/recruitment/list
- 猎聘公司页：https://www.liepin.com/company-jobs/8439665/
- 别名：微医
- 原编号：U0450
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:75
- 官网状态：有已核实入口
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：互联网医院／平台

```json
[
  {
    "url": "https://baidupc.guahao.com/recruitment/list",
    "bucket": "official_candidate_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题为‘招贤纳士｜微医’，可见售前解决方案专家（福建）、医疗AI产品经理（杭州）等中国境内职位，附部门、职责及‘申请岗位’字样。抓取文本尾部被截断；未确认职位是否仍接受投递。"
  },
  {
    "url": "https://www.liepin.com/company-jobs/8439665/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0450"
  }
]
```

### 华润三九 `C0108`
- 相关主体：华润三九
- 候选入口：https://wecruit.hotjob.cn/SU613834ecbef57c3b6383b50e/pb/social.html
- 猎聘公司页：https://m.liepin.com/company/3441408/
- 别名：华润三九
- 原编号：U0460
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:88
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：OTC／中药／慢病与健康消费

```json
[
  {
    "url": "https://m.liepin.com/company/3441408/",
    "bucket": "liepin_company_urls",
    "status": "历史页面可读·待核",
    "observed_on": "2026-12-23",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0460"
  },
  {
    "url": "https://wecruit.hotjob.cn/SU613834ecbef57c3b6383b50e/pb/social.html",
    "bucket": "official_candidate_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HTTP 200，正文仅有浏览器兼容性和需要 JavaScript 的提示；未见华润三九标识、招聘导航或职位行，主体与范围不能确认。"
  }
]
```

### 沃森生物 `C0109`
- 相关主体：沃森生物
- 候选入口：https://www.walvax.com/join_us
- 猎聘公司页：https://www.liepin.com/company-jobs/7936013/
- 别名：沃森生物
- 原编号：U0462
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:90
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：疫苗研发与产业化

```json
[
  {
    "url": "https://www.walvax.com/join_us",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "云南沃森生物技术股份有限公司官网‘加入我们’，面包屑显示‘总部’，有社会、校园和实习招聘分类及‘招聘信息’链接；正文仍有模板占位符，未见职位行，未核实总部以外或境外岗位。"
  },
  {
    "url": "https://www.liepin.com/company-jobs/7936013/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0462"
  }
]
```

### 成都先导（HitGen） `C0112`
- 相关主体：成都先导（HitGen／先导药物）
- 候选入口：https://www.hitgen.com/en/careers-position.html
- 猎聘公司页：https://www.liepin.com/company-jobs/7902274/
- 别名：成都先导（HitGen）；成都先导（HitGen／先导药物）
- 原编号：U0465
- 来源：companies_md_domestic；JD基线
- 来源编号：scope-180.csv:95；在招全表:81；在招全表:97
- 官网状态：有已核实入口
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：DEL 新药发现平台／科创板

```json
[
  {
    "url": "https://www.hitgen.com/en/careers-position.html",
    "bucket": "official_candidate_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "HitGen／成都先导 Position 页可见 Director of Business Development 等两条职位；地点筛选含 China、US，属跨国列表，未标明各行地点。"
  },
  {
    "url": "https://www.liepin.com/company-jobs/7902274/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0465"
  }
]
```

### 海创药业 `C0113`
- 相关主体：海创药业
- 候选入口：https://www.hinovapharma.com/recruit/index.html
- 猎聘公司页：https://www.liepin.com/company/8239793/
- 别名：海创药业
- 原编号：U0466
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:96
- 官网状态：有已核实入口
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：小分子创新药（前列腺癌等）；科创板

```json
[
  {
    "url": "https://www.liepin.com/company/8239793/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0466"
  },
  {
    "url": "https://www.hinovapharma.com/recruit/index.html",
    "bucket": "official_candidate_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "海创药业股份有限公司官网‘职业机会’，可见医学联络官 MSL、审计经理等职位行，示例地点为成都；页面另有分页链接，未核实其他页或境外岗位。"
  }
]
```

### 苑东生物 `C0114`
- 相关主体：苑东生物
- 候选入口：http://www.eastonpharma.cn/shzp/
- 猎聘公司页：https://www.liepin.com/company/2024459/
- 别名：苑东生物
- 原编号：U0467
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:97
- 官网状态：有已核实入口
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：中枢神经等创新药／制剂；科创板

```json
[
  {
    "url": "http://www.eastonpharma.cn/shzp/",
    "bucket": "official_candidate_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "标题为“社会招聘 - 成都苑东生物制药股份有限公司”。可见“QC”“生产操作员”及投递链接，工作地点标为成都市天府国际生物城、西源大道8号；未核实岗位时效。"
  },
  {
    "url": "https://www.liepin.com/company/2024459/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0467"
  }
]
```

### 纳米维景 `C0116`
- 相关主体：纳米维景
- 候选入口：https://www.nanovision.com.cn/Join/
- 猎聘公司页：https://www.liepin.com/company-jobs/8029321/
- 别名：纳米维景
- 原编号：U0474
- 来源：companies_md_domestic；JD基线
- 来源编号：scope-180.csv:105；已确认下架:2；已确认下架:3
- 官网状态：有已核实入口
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：高端影像（光子计数 CT 等）

```json
[
  {
    "url": "https://www.liepin.com/company-jobs/8029321/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0474"
  },
  {
    "url": "https://www.nanovision.com.cn/Join/",
    "bucket": "official_candidate_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "页脚署名纳米维景（南京）科技集团有限公司。社招和校招列表可见系统PE工程师（南京/上海）、软件工程师及算法实习生（北京/上海）等中国岗位，均标注发布日期和详情链接。"
  }
]
```

### 格式塔科技 `C0118`
- 相关主体：格式塔科技
- 候选入口：https://www.gestala.com/joinus
- 猎聘公司页：https://www.liepin.com/company-jobs/21496899/
- 别名：格式塔科技
- 原编号：U0485
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:115
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：超声波脑机接口／NeuroAI

```json
[
  {
    "url": "https://www.gestala.com/joinus",
    "bucket": "official_candidate_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "页面标识为 Gestala 格式塔科技。“Careers 加入我们”指回当前 /joinus，正文主要是公司使命、科研与新闻，未见招聘专栏、职位搜索或职位行。上海、成都为联系地址，招聘范围未确认。"
  },
  {
    "url": "https://www.liepin.com/company-jobs/21496899/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0485"
  }
]
```

### 微芯生物 `C0119`
- 相关主体：微芯生物
- 候选入口：https://www.chipscreen.com/jobs/joinus
- 猎聘公司页：https://www.liepin.com/company/9593238/
- 别名：微芯生物
- 原编号：U0494
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:124
- 官网状态：有已核实入口
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：创新药（表观遗传等）；港股／科创板相关

```json
[
  {
    "url": "https://www.liepin.com/company/9593238/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0494"
  },
  {
    "url": "https://www.chipscreen.com/jobs/joinus",
    "bucket": "official_candidate_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "深圳微芯生物科技股份有限公司官网‘职业机会／微芯直聘’，可见临床数据库经理（成都）、医学经理（上海）等职位行及城市筛选。页面称面向全球招募，但本次可见岗位在中国，未核实境外岗位。"
  }
]
```

### 先声药业 `C0121`
- 相关主体：先声药业
- 候选入口：https://www.simcere.com/jrwm/jrwm.aspx
- 猎聘公司页：https://m.liepin.com/company/5237154/
- 备注：待核：先声药业／先声医药
- 别名：先声药业
- 原编号：U0499
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:129
- 官网状态：有招聘入口·列表待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：创新药（江苏先声）

```json
[
  {
    "url": "https://m.liepin.com/company/5237154/",
    "bucket": "liepin_company_urls",
    "status": "历史页面可读·待核",
    "observed_on": "2026-12-23",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0499"
  },
  {
    "url": "https://www.simcere.com/jrwm/jrwm.aspx",
    "bucket": "official_candidate_urls",
    "status": "招聘入口可见·列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "先声药业官网“加入我们”有职位搜索外链“前往搜索”，页脚署名江苏先声药业有限公司；本页无职位行，招聘地域未标明。"
  }
]
```

### 云势软件 `C0122`
- 相关主体：云势软件
- 候选入口：http://www.forceclouds.com/joinus.html
- 别名：云势软件
- 原编号：U0501
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:140
- 官网状态：有已核实入口
- 猎聘状态：缺入口线索
- 归类提示：内资
- 业务：生命科学 CRM／SFE／主数据及临床套件（ForceClouds）

```json
[
  {
    "url": "http://www.forceclouds.com/joinus.html",
    "bucket": "official_candidate_urls",
    "status": "可见职位列表",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "云势软件“岗位需求”列出北京测试工程师、北京 Python 开发工程师、大连 PHP 开发工程师等中国岗位，附岗位职责和任职要求。页面另有“加载更多”。"
  }
]
```

### Clinflash `C0123`
- 相关主体：Clinflash（医慧杰）
- 候选入口：https://www.clinflash.net/joinUs/
- 猎聘公司页：https://www.liepin.com/company/13538813/
- 别名：Clinflash（医慧杰）
- 原编号：U0503
- 来源：companies_md_domestic
- 来源编号：scope-180.csv:142
- 官网状态：有候选入口·待核
- 猎聘状态：有候选入口·待核
- 归类提示：内资
- 业务：临床试验信息系统（EDC 等）

```json
[
  {
    "url": "https://www.clinflash.net/joinUs/",
    "bucket": "official_candidate_urls",
    "status": "页面可读·归属或列表待核",
    "observed_on": "2026-12-23",
    "source": "公开页面直访复核",
    "note": "页面署名“易迪希医药科技（浙江）股份有限公司（Clinflash）”，未见队列所称“医慧杰”。仅见招聘介绍和投递邮箱，无职位行；国内办公地址不能确定招聘范围。"
  },
  {
    "url": "https://www.liepin.com/company/13538813/",
    "bucket": "liepin_company_urls",
    "status": "历史线索·未访问",
    "source": "2026-12-23/evidence-112847/unit-coverage.jsonl:U0503"
  }
]
```

## 暂无招聘站

| 编号 | 名称 | 相关主体 | 猎聘公司页 | 原编号 |
|---|---|---|---|---|
| `C0126` | 默克 | 德国默克生命科学 Merck KGaA Life Science |  | U0005 |
| `C0142` | 布鲁克 | 布鲁克（北京）科技有限公司 |  | U0041 |
| `C0180` | 赛多利斯 | 赛多利斯科学仪器（北京）有限公司 |  | U0090 |
| `C0190` | 舒万诺 | 舒万诺投资（上海）有限公司 |  | U0103 |
| `C0204` | 凯杰 | 凯杰生物工程（深圳）有限公司 |  | U0124 |
| `C0205` | 沃特世 | 沃特世科技（上海）有限公司 |  | U0126 |
| `C0209` | biomerieux梅里埃 | 梅里埃诊断产品（上海）有限公司 |  | U0134 |
| `C0211` | 直观复星 | 直观复星医疗器械技术（上海）有限公司 |  | U0138 |
| `C0216` | Fujifilm 富士胶片 | 富士胶片（中国）投资有限公司 |  | U0157 |
| `C0254` | Solventum舒万诺 | Solventum Corporation |  | U0214 |
| `C0286` | 贝朗 | 贝朗医疗(上海)国际贸易有限公司 |  | U0252 |
| `C0295` | 联邦制药 | 联邦制药（中国）有限公司 | https://m.liepin.com/company/9518720/ | U0262 |
| `C0305` | 赛多利斯 | 赛多利斯（上海）贸易有限公司 |  | U0278 |
| `C0322` | 大博医疗 | 大博医疗科技股份有限公司 | https://www.liepin.com/company/8641730/ | U0305 |
| `C0323` | 药明生物 | 无锡药明生物技术股份有限公司 |  | U0307 |
| `C0341` | 药友制药 | 重庆药友制药有限责任公司 |  | U0331 |
| `C0342` | 瑞尔集团 | 北京瑞尔圣彬医疗科技有限公司 |  | U0332 |
| `C0344` | 高视医疗 | 高视医疗科技集团有限公司 | https://www.liepin.com/company-jobs/1765874/ | U0334 |
| `C0353` | 长风药业 | 长风药业股份有限公司 | https://www.liepin.com/company-jobs/9807153/ | U0344 |
| `C0371` | PSI 思艾（PSI CRO） | PSIPSI 思艾（PSI 医药研究） |  | U0365 |
| `C0372` | Costello Medical科思罗 | Costello Medical科思罗 |  | U0367 |
| `C0412` | Hyproca | 海普诺凯生物科技有限公司 | https://www.liepin.com/company-jobs/9604061/ | U0407 |
| `C0413` | 联影智融 | 联影智融 | https://www.liepin.com/company/10269031/ | U0415 |
| `C0414` | 与睿创新 | 与睿创新 | https://www.liepin.com/company/13273783/ | U0416 |
| `C0415` | 数坤科技 | 数坤科技 | https://www.liepin.com/company/9772955/ | U0420 |
| `C0416` | 医渡科技 | 医渡科技 | https://www.liepin.com/company/8537529/<br>https://www.liepin.com/company-jobs/8537529/ | U0422 |
| `C0417` | 零氪科技（LinkDoc） | 零氪科技（LinkDoc） | https://www.liepin.com/company/8004941/ | U0423 |
| `C0418` | 森亿智能 | 森亿智能 | https://www.liepin.com/company/8892437/ | U0424 |
| `C0419` | 东软医疗 | 东软医疗 | https://www.liepin.com/company/8750407/ | U0425 |
| `C0420` | 锦欣生殖／锦欣医疗 | 锦欣生殖 | https://www.liepin.com/company/12503439/ | U0427 |
| `C0421` | 锦欣生殖／锦欣医疗 | 锦欣医疗 | https://www.liepin.com/company/12503439/ | U0428 |
| `C0422` | 万东医疗 | 万东医疗 | https://www.liepin.com/company/9705123/ | U0433 |
| `C0423` | 厚凯医疗 | 厚凯医疗 | https://www.liepin.com/company/8184522/ | U0434 |
| `C0424` | 熙牛医疗 | 熙牛医疗 | https://www.liepin.com/company-jobs/9481830/ | U0436 |
| `C0425` | 医利捷 | 医利捷 | https://www.liepin.com/company-jobs/9495824/ | U0437 |
| `C0426` | 创业慧康 | 创业慧康 | https://www.liepin.com/company/7913355/ | U0439 |
| `C0427` | 久远银海 | 久远银海 | https://www.liepin.com/company/8114865/ | U0440 |
| `C0428` | 创信华安 | 创信华安 | https://www.liepin.com/company-jobs/21315517/ | U0441 |
| `C0429` | 塔极特 | 塔极特 | https://www.liepin.com/company/9715509/ | U0442 |
| `C0430` | 冠新软件 | 冠新软件 | https://www.liepin.com/company/8016685/ | U0443 |
| `C0431` | 众友信息 | 众友信息 |  | U0444 |
| `C0432` | 好医生云医疗 | 好医生云医疗 | https://www.liepin.com/company-jobs/9903177/ | U0445 |
| `C0433` | 新潮传媒 | 新潮传媒 | https://www.liepin.com/company/9272548/ | U0446 |
| `C0434` | 橘子花开科技 | 橘子花开科技 | https://www.liepin.com/company/13248835/ | U0447 |
| `C0435` | 星阵地科技 | 星阵地科技 | https://www.liepin.com/company/8473987/ | U0448 |
| `C0436` | 丁香园 | 丁香园／丁香医生 | https://m.liepin.com/company/6957860/ | U0451 |
| `C0437` | 恒瑞医药 | 恒瑞医药 | https://m.liepin.com/company/7868218/ | U0452 |
| `C0438` | 海思科 | 海思科 | https://m.liepin.com/company/8113615/ | U0456 |
| `C0439` | 成都生物制品研究所（国药中生成都） | 成都生物制品研究所（国药中生成都） |  | U0457 |
| `C0440` | 石药集团 | 石药集团 | https://www.liepin.com/company-jobs/9332664/ | U0458 |
| `C0441` | 科兴生物 | 科兴生物 | https://m.liepin.com/company/21286237/ | U0461 |
| `C0442` | 欧林生物 | 欧林生物 | https://www.liepin.com/company/7902640/ | U0468 |
| `C0443` | 迈科康 | 迈科康 | https://www.liepin.com/company/9335525/ | U0470 |
| `C0444` | 国药蓉生 | 国药蓉生 | https://www.liepin.com/company/8274817/ | U0471 |
| `C0445` | 云克药业 | 云克药业 |  | U0472 |
| `C0446` | 永新医疗 | 永新医疗 | https://www.liepin.com/company-jobs/8498038/ | U0473 |
| `C0447` | 睿健医药 | 睿健医药 | https://www.liepin.com/company-jobs/12204985/ | U0475 |
| `C0448` | 威斯克生物 | 威斯克生物 | https://www.liepin.com/company/12779969/ | U0476 |
| `C0449` | 百利天恒 | 百利天恒 | https://www.liepin.com/company-jobs/7864658/ | U0478 |
| `C0450` | 远大医药 | 远大医药 | https://www.liepin.com/company-jobs/3298349/ | U0479 |
| `C0451` | 通瑞生物 | 通瑞生物 | https://www.liepin.com/company/21291083/ | U0480 |
| `C0452` | 百裕制药 | 百裕制药 | https://www.liepin.com/company-jobs/5957229/ | U0481 |
| `C0453` | 博奥晶芯／博奥生物 | 博奥晶芯 | https://www.liepin.com/company/9917471/ | U0482 |
| `C0454` | 博奥晶芯／博奥生物 | 博奥生物 | https://www.liepin.com/company/9917471/ | U0483 |
| `C0455` | 希氏异构 | 希氏异构 |  | U0484 |
| `C0456` | 诺孚泰智能科技 | 诺孚泰智能科技 | https://www.liepin.com/company-jobs/21319719/ | U0486 |
| `C0457` | 京东方数字医学（成都） | 京东方数字医学（成都） | https://www.liepin.com/company/886895/ | U0487 |
| `C0458` | 因诺生物（INNOLIFE） | 因诺生物（INNOLIFE） |  | U0488 |
| `C0459` | 方田医创 | 方田医创 | https://www.liepin.com/company/13801441/ | U0489 |
| `C0460` | 途象科技 | 途象科技 |  | U0490 |
| `C0461` | 知图智能 | 知图智能 |  | U0491 |
| `C0462` | 图灵智界 | 图灵智界 |  | U0492 |
| `C0463` | 百信康智能科技 | 百信康智能科技 |  | U0493 |
| `C0464` | 协力制药 | 协力制药 | https://www.liepin.com/company-jobs/7902616/ | U0496 |
| `C0465` | 创芯生物（岷山创芯） | 创芯生物（岷山创芯） |  | U0497 |
| `C0466` | 华西岷山医疗机器人（研究院／产业化） | 华西岷山医疗机器人（研究院／产业化） |  | U0498 |
| `C0467` | 太美医疗 | 太美医疗 | https://www.liepin.com/company-jobs/7881233/ | U0500 |
| `C0468` | 百奥知 | 百奥知 | https://www.liepin.com/company-jobs/9615368/ | U0502 |
| `C0470` | 有临医药 | 有临医药 |  | U0506 |
| `C0471` | 阿里巴巴集团／阿里健康 | 阿里健康 |  | U0507 |
| `C0472` | 惠每移健 | 惠每移健 |  | U0508 |
| `C0473` | 辅诊康 | 辅诊康 |  | U0510 |
| `C0474` | 91360医学科技 | 91360医学科技 |  | U0511 |
| `C0475` | 联影未来门诊部（联影系） | 联影未来门诊部（联影系） |  | U0512 |
| `C0476` | 壹永科技 | 壹永科技 |  | U0513 |
| `C0477` | 莱迈医疗（泰格生态） | 莱迈医疗（泰格生态） |  | U0514 |
| `C0478` | 科大讯飞 | 科大讯飞 |  | U0515 |
| `C0479` | 全诊医学 | 全诊医学 |  | U0516 |
| `C0480` | 泰盟软件 | 泰盟软件 |  | U0519 |
| `C0481` | 天府惠民社区健康科技 | 天府惠民社区健康科技 |  | U0522 |

## 渠道

渠道线索不计官网覆盖。

| 编号 | 名称 | 相关主体 | 猎聘公司页 | 原编号 |
|---|---|---|---|---|
| `C0482` | Michael Page 代招 | Michael Page（代招渠道） |  | U0509 |
| `C0483` | 科锐国际（代招·雇主未披露） | 科锐国际（代招渠道） |  | U0518 |
| `C0484` | 猎头匿名（医药数字化） | 猎头匿名（医药数字化） |  | U0520 |

## 移出扫描的名称

这些名称没有招聘站，也不属于原国内名单、JD 基线或已有猎聘公司页。扫描不读这一节。

| 编号 | 名称 | 相关主体 | 猎聘公司页 | 原编号 |
|---|---|---|---|---|
| `C0127` | 通用电气医疗 | 通用电气医疗集团 |  | U0021 |
| `C0128` | 秋时医疗 | 秋时医疗 |  | U0026 |
| `C0129` | 苏州胶囊 | 苏州胶囊有限公司 |  | U0027 |
| `C0130` | 查士利华 | 查士利华微生物应用技术 (上海) 有限公司 |  | U0028 |
| `C0131` | 库克 | 库克（中国）医疗贸易有限公司 |  | U0029 |
| `C0132` | 维斯安 | 维斯安（上海）医疗器械有限公司 |  | U0030 |
| `C0133` | 美天旎 | 默天旎贸易（上海）有限公司 |  | U0031 |
| `C0134` | 查士利华 | 查士利华医药技术（上海）有限公司 |  | U0032 |
| `C0135` | 百美达 | 百美达医药科技（北京）有限公司 |  | U0033 |
| `C0136` | 索灵 | 索灵诊断医疗设备（上海）有限公司 |  | U0034 |
| `C0137` | 硕迪生物技术 | 上海硕迪生物技术有限公司 |  | U0035 |
| `C0138` | 史帝瑞 | 史帝瑞（上海）贸易有限公司 |  | U0037 |
| `C0139` | 亿比亚 | 亿比亚（北京）粒子加速器技术有限公司 |  | U0038 |
| `C0140` | 艾美睿德 | 艾美睿德（北京）临床医学研究有限公司 |  | U0039 |
| `C0141` | 欣可丽美学 | 欣可丽美学（上海）医疗科技有限公司 |  | U0040 |
| `C0143` | MEDPACE 医药科技 | 北京 MEDPACE 医药科技有限公司 |  | U0042 |
| `C0144` | 卓健医疗 | 卓健医疗服务有限公司 |  | U0043 |
| `C0145` | 科盛达 | 科盛达（上海）医药咨询有限公司 |  | U0044 |
| `C0146` | 嘉德诺 | 嘉德诺（上海）医疗器械有限公司 |  | U0045 |
| `C0147` | 西氏医药包装 | 西氏医药包装（中国）有限公司 |  | U0046 |
| `C0148` | 锐适 | 锐适医疗器械（上海）有限公司 |  | U0048 |
| `C0149` | 爱创科 | 爱创科（北京）医药信息咨询有限公司 |  | U0050 |
| `C0150` | 腾盛博药 | 腾盛博药医药技术（上海）有限公司 |  | U0051 |
| `C0151` | 迈楷信 | 迈楷信（上海）贸易有限公司 |  | U0052 |
| `C0152` | 瑞士奥克特珐玛 | 瑞士奥克特珐玛公司北京代表处 |  | U0053 |
| `C0153` | 杰克森 | 杰克森医疗科技（上海）有限公司 |  | U0055 |
| `C0154` | 捷利康 | 捷利康医药（中国）有限公司 |  | U0056 |
| `C0155` | 万益特 | 万益特（中国）投资有限公司 |  | U0058 |
| `C0156` | 基立福 | 基立福医药科技（上海）有限公司 |  | U0059 |
| `C0157` | 阿乔医疗设备 | 阿乔医疗设备（中国）有限公司 |  | U0060 |
| `C0158` | 卓尔 | 卓尔医疗产品（苏州）有限公司 |  | U0061 |
| `C0159` | 美源伯根 | 美源伯根（中国）医药有限公司 |  | U0062 |
| `C0160` | 拜恩泰科 | 拜恩泰科（中国）有限公司 |  | U0063 |
| `C0161` | 康维德 | 康维德（中国）医疗设备有限公司 |  | U0065 |
| `C0162` | 麦朗 | 麦朗（上海）医疗器材贸易有限公司 |  | U0066 |
| `C0163` | Sandoz | 山德士（中国）制药有限公司 |  | U0068 |
| `C0164` | 美考伯 | 美考伯医药科技（上海）有限公司 |  | U0069 |
| `C0165` | Clariness | 凯瑞莱斯（上海）信息咨询有限公司 |  | U0071 |
| `C0166` | 纳图斯 | 纳图斯 |  | U0072 |
| `C0167` | Medline | 美德耐医疗用品贸易（上海）有限公司 |  | U0073 |
| `C0168` | 阿特瑞克 | 阿特瑞克医疗科技有限公司 |  | U0074 |
| `C0169` | 瑞普利金公司 | 瑞普利金公司 |  | U0076 |
| `C0170` | 中美冠科 | 中美冠科生物技术（北京）有限公司 |  | U0077 |
| `C0171` | 豪雅 | 豪雅视力护理公司 |  | U0078 |
| `C0172` | 英特格拉生命科学 | 英特格拉生命科学有限公司 |  | U0079 |
| `C0173` | 唯它力 | 苏州万益特医疗用品有限公司 |  | U0081 |
| `C0174` | 汉瑞祥 | 汉瑞祥（中国）有限公司 |  | U0082 |
| `C0175` | 干细胞技术 | 干细胞技术有限公司 |  | U0083 |
| `C0176` | 理诺珐 | 理诺珐医疗器械（上海）有限公司 |  | U0084 |
| `C0177` | 欧彼乐 | 欧彼乐健康科技（上海）有限公司 |  | U0085 |
| `C0178` | 阿赞塔 | 阿赞塔生命科学 |  | U0088 |
| `C0179` | 库博 | 库博光学（中国）有限公司 |  | U0089 |
| `C0181` | 诺为泰全球临床研究有限公司 | 诺为泰全球临床研究有限公司 |  | U0091 |
| `C0182` | 拜安进 | 拜安进糖尿病护理公司 |  | U0092 |
| `C0183` | 爱康医药 | 爱康医药研究（上海）有限公司 |  | U0093 |
| `C0184` | 精准医药 | 精准医药研究（上海）有限公司 |  | U0094 |
| `C0185` | 安济盛 | 安济盛生物医药技术（广州）有限公司 |  | U0095 |
| `C0186` | 博莱科 | 上海博莱科信谊药业有限责任公司 |  | U0099 |
| `C0187` | 英佰达 | 英佰达医疗器械（上海）有限公司 |  | U0100 |
| `C0188` | 珀金埃尔默 | 珀金埃尔默企业管理（上海）有限公司 |  | U0101 |
| `C0189` | 史达德 | 史达德药业（北京）有限公司 |  | U0102 |
| `C0191` | 艾普迪 | 艾普迪实验器材制造（上海）有限公司 |  | U0104 |
| `C0192` | 精准医疗集团 | 精准医疗集团（上海）有限公司 |  | U0106 |
| `C0193` | 辉凌制药 | 辉凌制药股份有限公司 |  | U0108 |
| `C0194` | 阿尔法西格玛 | 阿尔法西格玛（北京）医药咨询有限公司 |  | U0109 |
| `C0195` | 阿拉玛生物 | 阿拉玛生物科学有限公司 |  | U0110 |
| `C0196` | 登士柏西诺德 | 登士柏西诺德（中国）医疗器械有限公司 |  | U0111 |
| `C0197` | 凯理斯 | 凯理斯医药科技发展（上海）有限公司 |  | U0112 |
| `C0198` | 新光维医疗 | 新光维医疗科技（苏州）股份有限公司 |  | U0113 |
| `C0199` | 百汇医院 | 上海百汇医院有限责任公司 |  | U0117 |
| `C0201` | 索诺瓦 | 索诺瓦听力技术（上海）有限公司 |  | U0119 |
| `C0202` | 广州市君信药业有限公司 | 广州市君信药业有限公司 |  | U0122 |
| `C0203` | 麦瑞通医疗器械（北京）有限公司 | 麦瑞通医疗器械（北京）有限公司 |  | U0123 |
| `C0206` | 康蒂思 | 康蒂思（上海）医疗器械有限公司 |  | U0129 |
| `C0208` | 徕博科医药研发（上海）有限公司 | 徕博科医药研发（上海）有限公司 |  | U0133 |
| `C0210` | 奥森多 | 奥森多医疗器械贸易（中国）有限公司 |  | U0136 |
| `C0212` | GenScript ProBio | 金斯瑞生物科技股份有限公司 |  | U0140 |
| `C0213` | 龙沙（中国）投资有限公司 | 龙沙（中国）投资有限公司 |  | U0142 |
| `C0214` | 维泰瑞隆 | 维泰瑞隆（北京）生物科技有限公司 |  | U0146 |
| `C0215` | 爱尔康（中国）眼科产品有限公司 | 爱尔康（中国）眼科产品有限公司 |  | U0153 |
| `C0217` | cochlear 澳科利耳 | 澳科利耳医疗器械（北京）有限公司 |  | U0158 |
| `C0218` | 通用电气 | 通用电气医疗系统贸易发展（上海）有限公司 |  | U0159 |
| `C0220` | GenScript 金斯瑞 | 南京金斯瑞生物科技有限公司 |  | U0162 |
| `C0221` | 费雪派克 | 费雪派克医疗器械（广州）有限公司 |  | U0169 |
| `C0222` | 奥比斯 | 美国国际奥比斯项目公司上海代表处 |  | U0173 |
| `C0223` | 科赴 | 科赴（上海）健康护理用品有限公司 |  | U0176 |
| `C0224` | 奥星 | 上海奥星制药技术装备有限公司 |  | U0177 |
| `C0225` | 艾尔建 | 艾尔建医疗器械（上海）有限公司 |  | U0178 |
| `C0226` | 德瑞 | 德瑞（广州）医疗服务投资有限公司 |  | U0179 |
| `C0227` | 美纳里尼 | 美纳里尼（中国）投资有限公司 |  | U0180 |
| `C0228` | 费森尤斯 | 费森尤斯医药用品（上海）有限公司 |  | U0181 |
| `C0229` | 百利高 | 百利高（上海）贸易有限公司 |  | U0183 |
| `C0230` | 维我软件 | 维我软件（上海）有限公司 |  | U0184 |
| `C0231` | 曼秀雷敦 | 曼秀雷敦（中国）药业有限公司 |  | U0185 |
| `C0232` | AGC生物制药 | AGC生物制药 |  | U0186 |
| `C0233` | 春风化雨 | 春风化雨（苏州）智能医疗科技有限公司 |  | U0187 |
| `C0234` | 迈瑞特医疗系统公司 | 迈瑞特医疗系统公司 |  | U0189 |
| `C0235` | 迈德来医疗 | 迈德来医疗用品（上海）有限公司 |  | U0190 |
| `C0236` | 奥科再生医疗 | 奥科再生医疗贸易（上海）有限公司 |  | U0192 |
| `C0237` | 万益特 | 万益特公司 |  | U0193 |
| `C0238` | 康维德 | 康维德（中国）医疗用品有限公司 |  | U0194 |
| `C0239` | 盈纬达 | 盈纬达（上海）医疗器械有限公司 |  | U0197 |
| `C0240` | 万睿视 | 万睿视影像设备（北京）有限公司 |  | U0198 |
| `C0241` | 元星智药 | 上海元炘执药科技有限公司 |  | U0199 |
| `C0242` | 宇道生物 | 上海宇道生物技术有限公司 |  | U0200 |
| `C0243` | 湖南伊鸿健康科技有限公司 | 湖南伊鸿健康科技有限公司 |  | U0201 |
| `C0244` | 艾迪康医学检验中心 | 艾迪康医学检验中心有限公司 |  | U0202 |
| `C0245` | 圆心科技 | 北京圆心科技集团股份有限公司 |  | U0203 |
| `C0246` | Ormco 奥美科 | 奥美科（上海）贸易有限公司 |  | U0204 |
| `C0247` | 科美博阳诊断技术(上海)有限公司 | 科美博阳诊断技术(上海)有限公司 |  | U0205 |
| `C0248` | 健适医疗 | 健适医疗科技集团 |  | U0206 |
| `C0249` | 英矽智能 | 英矽智能科技（上海）有限公司 |  | U0207 |
| `C0250` | 剂泰科技 | 剂泰科技（北京）股份有限公司 |  | U0208 |
| `C0251` | 奔曜科技 | 上海奔曜科技有限公司 |  | U0209 |
| `C0252` | TCL医疗 | 广州智汇盛科有限公司 |  | U0210 |
| `C0253` | 佳能医疗 | 佳能医疗系统研究开发（大连）有限公司 |  | U0213 |
| `C0255` | 欧蒙 | 欧蒙医学诊断（中国）有限公司 |  | U0215 |
| `C0256` | 稳健医疗（武汉）有限公司 | 稳健医疗（武汉）有限公司 |  | U0216 |
| `C0257` | 上海衍因科技有限公司 | 上海衍因科技有限公司 |  | U0217 |
| `C0258` | 广州佳途 | 广州佳途科技股份有限公司 |  | U0218 |
| `C0259` | 缔脉生物医药科技（上海）有限公司 | 缔脉生物医药科技（上海）有限公司 |  | U0219 |
| `C0260` | MoleculeMind分子之心 | 北京分子之心科技有限公司 |  | U0220 |
| `C0261` | 赛纽仕 | 赛纽仕医药信息咨询（北京）有限公司 |  | U0221 |
| `C0262` | 晖致制药（大连）有限公司 | 晖致制药（大连）有限公司 |  | U0223 |
| `C0263` | 苏州纳微科技股份有限公司 | 苏州纳微科技股份有限公司 |  | U0224 |
| `C0264` | 微创神通 | 微创神通医疗科技（上海）有限公司 |  | U0225 |
| `C0265` | 北京九强生物技术股份有限公司 | 北京九强生物技术股份有限公司 |  | U0226 |
| `C0266` | 北京伊美尔医疗科技集团股份公司 | 北京伊美尔医疗科技集团股份公司 |  | U0227 |
| `C0267` | 福寿康智慧医疗养老服务（上海）有限公司 | 福寿康智慧医疗养老服务（上海）有限公司 |  | U0228 |
| `C0268` | 远东宏信医院集团有限公司 | 远东宏信医院集团有限公司 |  | U0229 |
| `C0269` | 凯莱英 | 凯莱英生命科学技术（天津）有限公司 |  | U0230 |
| `C0270` | 辽宁上药好护士药业（集团）有限公司 | 辽宁上药好护士药业（集团）有限公司 |  | U0231 |
| `C0271` | HCA Healthcare | HCA 医疗保健公司 |  | U0235 |
| `C0272` | Cencora | Cencora公司 |  | U0236 |
| `C0273` | 沃博联 | 沃博联 |  | U0237 |
| `C0274` | 嘉德诺 | 嘉德诺健康集团 |  | U0238 |
| `C0275` | 麦克森 | 麦克森公司 |  | U0239 |
| `C0276` | CVS | CVS Health公司 |  | U0240 |
| `C0277` | 皮尔法伯医疗科技 | 皮尔法伯(上海)医疗科技有限公司 |  | U0241 |
| `C0278` | 同科林 | 同科林医疗仪器（上海）有限公司 |  | U0242 |
| `C0279` | 西斯比亚 | 西斯比亚（北京）医药技术研究有限责任公司 |  | U0243 |
| `C0280` | 北京万全阳光医学技术有限公司 | 北京万全阳光医学技术有限公司 |  | U0244 |
| `C0281` | 诺为泰 | 诺为泰医药科技（上海）有限公司 |  | U0245 |
| `C0282` | 喜来健医疗器械（北京）有限公司 | 喜来健医疗器械（北京）有限公司 |  | U0248 |
| `C0283` | 菲特兰 | 珠海菲特兰医疗科技有限公司 |  | U0249 |
| `C0284` | 航卫 | 航卫通用电气医疗系统有限公司 |  | U0250 |
| `C0285` | 药明合联 | 无锡药明合联生物技术有限公司 |  | U0251 |
| `C0287` | 心玮 | 上海心玮医疗科技股份有限公司 |  | U0253 |
| `C0288` | 富士医疗 | 富士医疗技术服务（上海）有限公司 |  | U0254 |
| `C0289` | 广州市君信药业有限公司上海分公司 | 广州市君信药业有限公司上海分公司 |  | U0255 |
| `C0290` | 浙江海正药业股份有限公司 | 浙江海正药业股份有限公司 |  | U0256 |
| `C0291` | 北京泰德制药股份有限公司 | 北京泰德制药股份有限公司 |  | U0258 |
| `C0293` | 烟台澳斯邦生物工程有限公司 | 烟台澳斯邦生物工程有限公司 |  | U0260 |
| `C0294` | 波士顿常春藤 | 青岛波仕顿常春藤医疗有限公司深圳分公司 |  | U0261 |
| `C0296` | 和利康源 | 北京和利康源医疗科技有限公司 |  | U0263 |
| `C0297` | 上海森松制药设备工程有限公司 | 上海森松制药设备工程有限公司 |  | U0265 |
| `C0298` | 深圳麦科田生物医疗技术股份有限公司 | 深圳麦科田生物医疗技术股份有限公司 |  | U0266 |
| `C0299` | 浙江时迈药业有限公司 | 浙江时迈药业有限公司 |  | U0267 |
| `C0300` | 英科新创 | 英科新创（厦门）科技股份有限公司 |  | U0269 |
| `C0301` | 上海莱士 | 上海莱士血液制品股份有限公司 |  | U0272 |
| `C0302` | 爱思开医疗管理（无锡）有限公司 | 爱思开医疗管理（无锡）有限公司 |  | U0273 |
| `C0303` | 德睿智药 | 杭州德睿智药科技有限公司 |  | U0274 |
| `C0304` | 普沐生物 | 普沐（北京）生物科技有限公司 |  | U0277 |
| `C0306` | 迪哲 | 迪哲（江苏）医药股份有限公司 |  | U0279 |
| `C0307` | 阿诺生物医药 | 杭州阿诺生物医药科技有限公司 |  | U0280 |
| `C0308` | 3sbio 三生制药 | 三生制药 |  | U0283 |
| `C0309` | 保诺-桑迪亚 | 上海润诺生物科技有限公司 |  | U0284 |
| `C0310` | 贝达药业 | 贝达药业股份有限公司 |  | U0285 |
| `C0311` | 爱琅 | 爱琅（上海）医疗器械有限公司 |  | U0287 |
| `C0312` | 法莫斯特医药科技(上海)有限公司 | 法莫斯特医药科技(上海)有限公司 |  | U0288 |
| `C0313` | 泰利福医疗器械商贸（上海）有限公司 | 泰利福医疗器械商贸（上海）有限公司 |  | U0289 |
| `C0314` | 智新浩正 | 苏州智新浩正再生医学科技有限公司 |  | U0290 |
| `C0315` | 桑迪亚医药技术（上海）有限责任公司 | 桑迪亚医药技术（上海）有限责任公司 |  | U0291 |
| `C0316` | 上海鼎医信息技术有限公司 | 上海鼎医信息技术有限公司 |  | U0292 |
| `C0317` | 国药集团同济堂（贵州）制药有限公司 | 国药集团同济堂（贵州）制药有限公司 |  | U0297 |
| `C0318` | 和黄药业 | 上海和黄药业有限公司 |  | U0298 |
| `C0319` | 深圳市康哲药业有限公司 | 深圳市康哲药业有限公司 |  | U0299 |
| `C0320` | 美迪西生物医药 | 上海美迪西生物医药股份有限公司 |  | U0301 |
| `C0321` | 哈药集团有限公司 | 哈药集团有限公司 |  | U0303 |
| `C0324` | 凯莱英医药集团 | 凯莱英医药集团（天津）股份有限公司 |  | U0308 |
| `C0325` | 宁波美诺华 | 宁波美诺华药业股份有限公司 |  | U0311 |
| `C0326` | 荣昌生物制药（烟台）股份有限公司 | 荣昌生物制药（烟台）股份有限公司 |  | U0313 |
| `C0327` | 键嘉医疗 | 杭州键嘉医疗科技股份有限公司 |  | U0314 |
| `C0328` | 安图生物工程 | 郑州安图生物工程股份有限公司 |  | U0315 |
| `C0329` | 和睦家医院 | 北京和睦家医院有限公司 |  | U0316 |
| `C0330` | 南京品生医学检验实验室有限公司 | 南京品生医学检验实验室有限公司 |  | U0317 |
| `C0331` | 云康集团 | 云康健康产业集团有限公司 |  | U0318 |
| `C0332` | 施强集团 | 浙江施强集团有限公司 |  | U0319 |
| `C0333` | 广东一方制药有限公司 | 广东一方制药有限公司 |  | U0320 |
| `C0334` | 天津九州通达 | 天津九州通达医药有限公司 |  | U0322 |
| `C0335` | 澳美制药 | 深圳澳美制药技术开发有限公司 |  | U0323 |
| `C0336` | 联亚药业 | 南通联亚药业股份有限公司 |  | U0325 |
| `C0337` | 迪哲（上海） | 迪哲（上海）医药有限公司 |  | U0326 |
| `C0338` | 诺一迈尔 | 诺一迈尔（苏州）医学科技有限公司 |  | U0327 |
| `C0339` | 臻格生物 | 上海臻格生物技术有限公司 |  | U0328 |
| `C0340` | 江苏先声医药科技有限公司 | 江苏先声医药科技有限公司 |  | U0329 |
| `C0343` | 杭州德诺睿华医疗科技有限公司 | 杭州德诺睿华医疗科技有限公司 |  | U0333 |
| `C0345` | 腾迈医药 | 上海腾迈医药科技有限公司 |  | U0335 |
| `C0346` | 凯瑞斯德生化（苏州）有限公司 | 凯瑞斯德生化（苏州）有限公司 |  | U0336 |
| `C0347` | 玻思韬控释药业 | 广州玻思韬控释药业有限公司 |  | U0337 |
| `C0348` | 比逊医疗 | 比逊（上海）医疗科技有限公司 |  | U0338 |
| `C0349` | 普米斯 | 普米斯生物技术（珠海）有限公司 |  | U0339 |
| `C0350` | 三迭纪医药 | 南京三迭纪医药科技有限公司 |  | U0340 |
| `C0351` | 百特 | 百特（中国）贸易有限公司 |  | U0342 |
| `C0352` | 南京正大天晴 | 南京正大天晴制药有限公司 |  | U0343 |
| `C0354` | 中藥控股 | 中國中藥控股有限公司 |  | U0345 |
| `C0355` | 北京诺诚健华医药科技有限公司 | 北京诺诚健华医药科技有限公司 |  | U0346 |
| `C0356` | 神威2024年校园招聘 | 神威药业集团有限公司 |  | U0347 |
| `C0357` | 江苏荃信生物医药股份有限公司 | 江苏荃信生物医药股份有限公司 |  | U0349 |
| `C0358` | 华润江中制药集团有限责任公司 | 华润江中制药集团有限责任公司 |  | U0350 |
| `C0359` | 稳健医疗用品股份有限公司 | 稳健医疗用品股份有限公司 |  | U0351 |
| `C0360` | 南京优科生物医药股份有限公司 | 南京优科生物医药股份有限公司 |  | U0352 |
| `C0361` | 山东绿叶制药有限公司 | 山东绿叶制药有限公司 |  | U0353 |
| `C0362` | 复宏汉霖 | 上海复宏汉霖生物技术股份有限公司 |  | U0354 |
| `C0363` | 深圳市精锋医疗科技股份有限公司 | 深圳市精锋医疗科技股份有限公司 |  | U0355 |
| `C0364` | 正大天晴药业集团股份有限公司 | 正大天晴药业集团股份有限公司 |  | U0356 |
| `C0365` | 合富（中国）医疗科技股份有限公司 | 合富（中国）医疗科技股份有限公司 |  | U0357 |
| `C0366` | 广东博迈医疗科技股份有限公司 | 广东博迈医疗科技股份有限公司 |  | U0358 |
| `C0367` | 上海则正医药科技股份有限公司 | 上海则正医药科技股份有限公司 |  | U0359 |
| `C0368` | 北京博瑞霖医疗管理咨询有限公司 | 北京博瑞霖医疗管理咨询有限公司 |  | U0360 |
| `C0369` | PDD百时益 | 百时益医药研发（北京）有限公司 |  | U0362 |
| `C0370` | 诺辉健康 | 杭州诺辉健康科技有限公司 |  | U0364 |
| `C0373` | 美国宠物兽医医院 | 美国宠物兽医医院集团 |  | U0368 |
| `C0374` | 奈米谱 | 奈米谱科技 (上海) 有限公司 |  | U0369 |
| `C0375` | 铝图保温材料 | 上海铝图保温材料有限公司 |  | U0370 |
| `C0376` | 思百拓 | 思百拓（上海）仪器科技有限公司 |  | U0371 |
| `C0377` | Amplify Health | Amplify Health (Hong Kong) Ltd |  | U0372 |
| `C0378` | 爱德士 | 爱德士缅因生物制品贸易（上海）有限公司 |  | U0373 |
| `C0379` | 柯弗思 | 柯弗思（上海）贸易有限公司 |  | U0374 |
| `C0380` | 保柏 | 保柏（中国）有限公司 |  | U0375 |
| `C0381` | 西格纳 | 西格纳健康科技（上海）有限公司 |  | U0376 |
| `C0382` | 爱博新皮 | 爱博新皮 |  | U0377 |
| `C0383` | 帕菲克 | 帕菲克（上海）生物科技有限公司 |  | U0378 |
| `C0384` | 信诺健康 | 美国信诺健康保险集团 |  | U0379 |
| `C0385` | 澳美维奥 | 澳美维奥（中国）有限公司 |  | U0380 |
| `C0386` | Elanco 礼蓝动保 | 礼蓝（上海）动物保健有限公司 |  | U0381 |
| `C0387` | 硕腾 | 硕腾生物制药有限公司 |  | U0382 |
| `C0388` | 菲欧曼 | 菲欧曼（上海）医学科技有限公司 |  | U0383 |
| `C0389` | 诗华 | 诗华诺康科技发展（北京）有限公司 |  | U0384 |
| `C0390` | 伽玛 | 伽玛卫生消毒用品（佛山）有限公司 |  | U0385 |
| `C0391` | 诺和新元 | 诺和新元（苏州）生物制造有限公司 |  | U0386 |
| `C0392` | 维克 | 维克贸易（上海）有限公司 |  | U0387 |
| `C0393` | 成都君纳赛德企业管理咨询 | 成都君纳赛德企业管理咨询有限公司 |  | U0388 |
| `C0394` | Molina医疗 | Molina Healthcare公司 |  | U0389 |
| `C0395` | Elevance Health | Elevance Health公司 |  | U0390 |
| `C0396` | 联合健康 | 联合健康集团 |  | U0391 |
| `C0397` | 哈门那 | 哈门那公司 |  | U0392 |
| `C0398` | Centene | Centene公司 |  | U0393 |
| `C0399` | 中新（苏州）生命科技产业发展有限公司 | 中新（苏州）生命科技产业发展有限公司 |  | U0394 |
| `C0400` | 瑞派宠物 | 瑞派宠物医院管理股份有限公司 |  | U0395 |
| `C0401` | KNF | 凯恩孚科技（上海）有限公司 |  | U0396 |
| `C0402` | 水滴科技 | 北京水滴科技集团有限公司 |  | U0397 |
| `C0403` | 山东信得科技股份有限公司 | 山东信得科技股份有限公司 |  | U0398 |
| `C0404` | 硕腾（上海）企业管理有限公司 | 硕腾（上海）企业管理有限公司 |  | U0399 |
| `C0405` | 新瑞鹏宠物医疗 | 新瑞鹏宠物医疗集团有限公司 |  | U0400 |
| `C0406` | 帕潘纳（北京）科技有限公司 | 帕潘纳（北京）科技有限公司 |  | U0401 |
| `C0407` | 荷兰皇家帝斯曼集团（亚洲）有限公司 | 荷兰皇家帝斯曼集团（亚洲）有限公司 |  | U0402 |
| `C0408` | 杭州博岳生物技术有限公司 | 杭州博岳生物技术有限公司 |  | U0403 |
| `C0409` | 和谐健康保险股份有限公司 | 和谐健康保险股份有限公司 |  | U0404 |
| `C0410` | 申联生物医药（上海）股份有限公司 | 申联生物医药（上海）股份有限公司 |  | U0405 |
| `C0411` | 启昇（上海）生物科技有限公司 | 启昇（上海）生物科技有限公司 |  | U0406 |
