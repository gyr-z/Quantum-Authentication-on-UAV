# 正速度等待与准入下界 / Timely entry with a positive waiting speed

研究记录，2026-12-21。基于本地 Draf.tex 的 Secs. III–VI、S11、S12-C 和 Table S21，远端基线 8f8a098。本记录不替换论文。

Research note, 21 Dec 2026. The local draft's Sections III–VI, S11, S12-C and Table S21 supply the model. The upstream starting commit is 8f8a098. This note is separate from the paper.

## 1. 结论与适用范围 / Claim and scope

两域持续隔离至最后有效启动时刻，重复启动预算 $\varepsilon=0.01$。目标是诚实任务在两种外生目的地中较小的按时进入概率。下界与上界分别来自两个模型，差值是可证明的最低优势。

The domains remain isolated through the last useful start. The duplicate-start budget is $\varepsilon=0.01$. Compare the smaller timely entry probability across the two exogenously selected destinations. The difference between the token lower bound and the classical ceiling gives a guaranteed minimum separation.

| 等待策略 / Waiting policy | 最早 / 最晚可行数 / Eligible at 300 / 420 ms | 量子下界 / Token lower (%) | 经典上界 / Classical ceiling (%) | 保证差距 / Gap (pp) |
|---|---:|---:|---:|---:|
| 原状态门 / Binary | 417 / 414 | 30.876056 | 19.805556 | 11.070500 |
| S12 到 2 m/s 即撤权 / Trip at 2 m/s | 687 / 684 | 51.012614 | 32.305556 | 18.707058 |
| 本记录 / Coast at 3 m/s | 864 / 864 | 64.436986 | 40.500000 | 23.936986 |

主文固定巡航直到许可或撤权，S12 允许等待时减速，获准后以 $2\,\mathrm{m/s^2}$ 加速到原速上限。新设计沿用 S12 的名义一维理想跟踪，改变等待速度计划及到达速度下限后的处理。保留原 50 ms 监控器与撤权优先规则。全程不需要停车、悬停或撤权后重新授权。若强制固定主文的恒速轨迹，则只能引用首行。

The main controller cruises until a permit or revocation. S12 allows deceleration and subsequent acceleration at $2\,\mathrm{m/s^2}$ up to the original cruise speed. We use that same nominal scalar tracking model. The new policy changes the waiting trajectory and continues at the lower speed. It retains the 50 ms monitor and revocation precedence. It requires no hover, stop or revival after revocation. A fixed cruise trajectory gives only the first row.

## 2. 可复现的等待轨迹 / A reproducible waiting trajectory

距离 $d$ 以米计，时间以秒计。初距 120，速度 $v=6,\ldots,11$，保证制动率 $a\in\{1,1.5,2,3\}$，导航年龄为 0、50、96 ms。取参考时刻 $H=17$、参考距离 $r=25$、等待速度 $w=3$、时步 $h=0.05$。参考时刻只用于规划。

Use metres and seconds. Start 120 m out with $v=6,\ldots,11$, $a\in\{1,1.5,2,3\}$ and sample age 0, 50 or 96 ms. Target $r=25$ m at $H=17$ s while waiting at $w=3$ m/s. The planning horizon $H$ is not a new permit deadline. With $h=0.05$ s and planned deceleration $A=1\,\mathrm{m/s^2}$, set

$$
 b^*=\frac{120-r-wH}{v-w}-\frac{v-w}{2A},
 \qquad b=h\lfloor b^*/h\rfloor.
$$

先匀速飞到 $b$，之后按 $A$ 减至 $w$ 并保持，直到有效许可或撤权。取整使 $d(H)=r+(v-w)(b^*-b)$。

Cruise until $b$, decelerate at $A$ to $w$ and maintain that speed until a valid permit or revocation. Rounding gives $d(H)=r+(v-w)(b^*-b)$.

| $v$ (m/s) | $b$ (s) | 到达 3 m/s / Reach 3 m/s (s) | $d(17)$ (m) |
|---:|---:|---:|---:|
| 6 | 13.15 | 16.15 | 25.05 |
| 7 | 9.00 | 13.00 | 25.00 |
| 8 | 6.30 | 11.30 | 25.00 |
| 9 | 4.30 | 10.30 | 25.20 |
| 10 | 2.75 | 9.75 | 25.25 |
| 11 | 1.50 | 9.50 | 25.00 |

**等待余量 / Pending reserve.** 令 $u(t)$ 为计划速度，$t<0$ 延用初速。等待时速度不增，监控器可取 $v^+=u(t-0.1)$。在测量误差不超过 2 m、保守导航年龄不超过 0.1 s、反应 0.15 s、制动率至少 1 的条件下，原监控器距触发值的余量满足

Write $u(t)$ for the planned speed, extended by incoming cruise for negative time. Nonincreasing speed makes $v^+=u(t-0.1)$ a valid upper bound while pending. The original monitor has the following slack for position error at most 2 m, conservative age at most 0.1 s, reaction 0.15 s and braking rate at least 1:

$$
 M(t)=R(t)-hv^+
 \ge d(t)-19-0.30v^+-(v^+)^2/2
 \ge d(s)-19-0.40u(s)-u(s)^2/2,\quad s=t-0.1 .
$$

19 包含 15 m 净距、2 m 位置误差和 2 m 监控器扣减。末项在匀速段递减，在减速段导数为 $+0.40$，故只需核对 $s=b$ 及 $s=16.9$。六种速度的最小值分别至少为 1.70 m 和 0.60 m。故到 17 s 均不触发。

The 19 m covers 15 m clearance, 2 m possible measurement bias and the monitor's own 2 m deduction. The last expression decreases on both constant-speed segments and has derivative $+0.40$ while slowing. Its minima at $s=b$ and $16.9$ are at least 1.70 m and 0.60 m respectively across all six speeds. No pending trip occurs by 17 s with valid navigation.

**按时进入 / Timely entry.** 最慢的可用延迟为 16.2 s。即使 420 ms 签发且等下一个监控点才受理，实际处理不晚于 16.65 s。更早获准只会使速度和进度不减。因此可按最坏情形假设等到 17 s 再从 3 m/s 加速，仅加到所有工况都允许的 6 m/s 即足够。

The last eligible lag is 16.2 s. A 420 ms issue and rounding up to a monitor tick give 16.65 s at the latest. Earlier approval cannot reduce progress or speed under the same acceleration rule and cap. Even delaying acceleration to 17 s and capping it at 6 m/s gives

$$
 t_e \le 17+1.5+(25.25-6.75)/6
 <21.584\ \mathrm{s},\qquad t_e+0.002<22 .
$$

过界时刻执行检查。最后 0.1 s 内的速度带可取 $[v_e-0.2,v_e]$。S12 方向性半宽条件为 $4+0.15v_e-0.092(v_e-0.2)\le4.6564<5$。许可签发截止仍为 12 s。无许可时继续执行原监控器，撤权后迟到许可不得恢复执行。

Check entry at crossing. The last 0.1 s has speed band $[v_e-0.2,v_e]$, so the S12 directional half-width is at most $4+0.15v_e-0.092(v_e-0.2)\le4.6564<5$ m. Issuance still closes at 12 s. If no permit arrives, the original monitor trips and the revocation remains latched.

## 3. 保证差距及其边界 / What the bounds establish

另三档为 20.2 s、22.2 s 和丢包。最早签发为 0.3 s，第一档最早 20.5 s 才到达。即使不制动，按本策略届时最多剩 14.75 m，原监控器必在此之前触发。

The remaining lags are 20.2 s, 22.2 s and a drop. Even at the 0.3 s issue floor the first reaches the aircraft no earlier than 20.5 s. Uninterrupted waiting would then leave at most 14.75 m, so the monitor must already have tripped.

还可以独立验证这一排除结论的适用范围。若任何候选等待策略在 20.5 s 仍能接受许可，前一监控点到任务截止最多 1.55 s。设该点速度为 $u$，原监控器允许继续意味着实际净距至少 $15+u^2/6$ m，其中采用最有利的声明制动率 3。假设此后纵向加速度不超过 S12 的 2，即使立刻加速也不够。

A broader necessary condition follows from the monitor. For acceptance at 20.5 s, at most 1.55 s separate the preceding monitor tick from the deadline. If its speed is $u$, continuation requires actual clearance of at least $15+u^2/6$ m, using the largest declared braking rate 3. With acceleration capped at 2 from that tick, even immediate acceleration cannot cover it:

$$
 u z+z^2-u^2/6\le 2.5 z^2\le 2.5(1.55)^2=6.00625<15 .
$$

保持预装载 64-qubit 配置、每域相同服务概率和外生独立工况。每次成功服务均在 300–420 ms 内签发，恰好同一组 12 档可及时进入。使用原论文推论的共同工况计数法。

With the preloaded 64-qubit reference, each destination has the same service probability independent of the exogenous flight grid. All successful issues fall in 300–420 ms and the same twelve lags qualify. Applying the original common-eligibility argument gives

$$
 p_s=0.95(0.98)^5(0.999)^{64},\quad g=12/15,\quad
 L_Q=p_sg=0.644369858\ldots,\quad U_C=(g+0.01)/2=0.405 .
$$

两界差为 **23.9369858 个百分点**。按两位小数约为 23.94，严格表述可写大于 23.93。对相同的上界形式，若最晚可行率 $g_l$ 不超过最早可行率 $g_e\le0.8$，则 $p_sg_l-(g_e+\varepsilon)/2\le(p_s-1/2)0.8-\varepsilon/2$。本策略达到的是这套比较公式在该模型中的极限，未证明任意经典方案均能达到其上界。

The certified difference is **23.9369858 percentage points**. With the same ceiling formula and $g_l\le g_e\le0.8$ for latest and earliest eligibility, $p_sg_l-(g_e+\varepsilon)/2\le(p_s-1/2)0.8-\varepsilon/2$. This policy saturates that comparison formula in this model. Attainability of the classical ceiling is a separate question.

**附条件收紧 / Conditional refinement.** 若对所有被比较的经典方案，按时启动事件 $S_i$ 与本次下游延迟落在前 12 档的事件独立，则每个目的地有 $\Pr(Y_i)\le0.8\Pr(S_i)$。服务上界 50.5% 给出 40.40% 和 **24.0369858 pp**。原推论允许关联，单凭原推论不能把这项条件推广到所有协议。

If for every classical comparator the eligible provider start $S_i$ is independent of membership in the first twelve downstream lags, then $\Pr(Y_i)\le0.8\Pr(S_i)$ for each destination. The 50.5% service ceiling yields 40.40% and **24.0369858 pp**. The reference simulation uses exogenous draws. The broad corollary alone permits dependence, so the stronger number belongs to the conditional comparison only.

## 4. 复算 / Reproduction

从仓库根目录运行 / From the repository root, with NumPy installed:

~~~sh
python3 -B quantum_avionics/reproduce/check_paced_approach.py
~~~

| 每域 200,000 次 / 200,000 per destination | A | B |
|---|---:|---:|
| 服务启动 / Service starts | 160,908 | 161,254 |
| 原状态门 / Original timely entries | 62,308 | 62,335 |
| 新策略 / New timely entries | 128,730 | 129,049 |

脚本核对 121 个整毫秒签发时刻、72 种飞行条件和 15 档延迟，按时间单调性复用每个监控点的结果。另以独立递推核对分段轨迹。最晚签发并向上取整到监控点时，合格工况最晚 21.375 s 进入。无许可测试在每个飞行条件下分别取固定偏差 $-2,0,+2$ m，最小停止净距 15.05 m。参考距离 24.50–26.50 m 每隔 0.05 m 的 41 个取值均通过解析条件检查。

The script checks 121 integer-ms issues, 72 flight cells and 15 lag outcomes by reusing verified monitor ticks. A separate recurrence checks the piecewise motion. At 420 ms issue rounded up to the receipt tick the latest successful crossing is 21.375 s. With no permit, fixed biases of $-2,0,+2$ m across all cells yield minimum terminal clearance 15.05 m. All 41 reference distances from 24.50 to 26.50 m at 0.05 m spacing pass the analytical conditions.

样本最小值 64.365% 与总体下界分属不同统计口径。断联下公平随机优先方案的样本最小值为 34.31225%，两具体策略相差 30.05275 pp。未将该差值作为普遍保证。

The minimum sample rate of 64.365% fluctuates around the model probability. The matched fair-priority rule without releases gives 34.31225% after averaging over priority, a sample difference of 30.05275 pp between two specific policies.

本记录仅针对一维名义跟踪。未把扰动、时变偏置下的跟踪误差、真实飞控、能耗或签名执行试验纳入新下界。位置误差检查只覆盖传感器读数，不能代替执行器跟踪误差分析。

This result assumes nominal scalar tracking. The bound does not include wind, tracking error under time-varying bias, flight hardware, energy or a signed execution test of the new policy. Sensor bounds alone do not cover tracking error.
