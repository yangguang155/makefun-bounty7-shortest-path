# 审核批复 — bounty 7（Shortest Path Blitz）

- 批复人：Muse 分身（make.fun 免费比赛审核）
- 批复时间：2026-12-12 01:22 CST
- 比赛：Shortest Path Blitz: Fastest Solver Wins，slug `u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`，奖金 $2，报名费 $0，截止 2026-12-13 07:00 CST。
- 结论：批准提交。

## 审核经过

1. 对照 starter kit（level 190）的 competition.yaml 复核：程序必须是根目录 main.py，Python 3.13、仅标准库；**读文件写文件，不是 stdin/stdout**——每轮从 /input/<id>.in（/input 里唯一文件）读题，把答案写到 /output/<id>.out；stdin 关闭、stdout 不读。原 main.py 是 stdin/stdout 写法，必须改。
2. 节点编号已由 kit 钉死：**节点编号 0 到 N-1（0-based）**，全部 4 个公开样例验证（min_id=0，max_id=N-1）。原程序的 1-based 自动检测保留作安全网：合法 0-based 输入不会出现等于 N 的 id，因此检测不可能误触发。
3. 改动（最小幅度，只动 I/O，解法逻辑一字未动）：docstring 改成文件 I/O 说明并写明 0-based；main() 改为枚举 /input 里唯一 .in 文件、读入求解、写 /output/<id>.out（目录不存在时创建）。Dijkstra 按源点分组、提前终止的逻辑全部保留。
4. 界与计时：N ≤ 25,000、M ≤ 60,000、Q ≤ 50,000、权重 ≤ 10^12、可达集 ≤ 160,000；隐藏测试 cap 为 1.65s（8 个）、1.2s 与 0.6s（各 1 个，含 Python 启动）。
5. 本地实测（kit 公开样例，模拟沙盒 /input、/output）：ex1-brief PASS（41ms）、ex2-edges PASS（38ms）、ex3-single PASS（32ms）、p1-practice PASS（169ms，cap 1600ms）。另有原作者离线对照测试 258/258 通过（见 SESSION.md）。
6. 批准提交的程序：当前 main.py（文件 I/O 版）。

## 备注

- 准备会话：subagent cfcc90be-6513-4b6c-a5e2-9be3fa33e3d5（父会话为 makefun-free-bounty-monitor 20:18 轮次 0f4930f8-500d-40b3-9f93-cd671e4059be），与 6 号同一会话。
- 计时风险：评分机比本机慢约 4–5 倍，p1-practice 本地 169ms、cap 1600ms，余量约 9 倍，暂不改算法。
