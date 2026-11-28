"""Only recitable templates and functional sentences; no instructional cards."""

# (Chinese function, English template). Every line is ready to memorize.
SMALL = [
('S01','邀请＋介绍活动',[
 ('邀请参加活动并担任角色','【主办方】 is preparing 【活动】, and we would love to have you join us as 【受邀角色】.'),
 ('说明邀请对方的理由','Your experience in 【专业领域】 would add a useful perspective.'),
 ('交代时间地点','We will meet at 【地点】 on 【日期】 at 【时间】.'),
 ('介绍活动内容','Participants will 【活动一】 and 【活动二】.'),
 ('邀请发言并照顾对方时间','A short talk from you about 【发言主题】 would fit the program well. We can arrange the talk around your availability.'),
 ('请求回复并提供后续帮助','Could you tell me by 【回复期限】 whether you can attend? I can then send you 【后续材料】 and discuss 【所需协助】.')
 ],[2,3,1], [0,4,5]),
('S02','接受邀请＋介绍发言内容',[
 ('明确接受邀请','The invitation to speak about 【讲座主题】 sounds excellent, and I can attend the session on 【日期】.'),
 ('表达愿意分享','I would be pleased to share some practical ideas with 【听众】.'),
 ('介绍发言的三个环节','My talk will begin with 【要点一】. I will then discuss 【要点二】. To finish, I plan to 【最后环节】.'),
 ('说明发言与听众的联系','This should keep the session closely connected to their own experience.'),
 ('确认设备需求','Could you confirm the availability of 【所需设备】? That will help me decide how to present 【展示内容】 clearly.')
 ],[2,2,1],[0,2,4]),
('S03','婉拒邀请＋替代安排',[
 ('回应并婉拒邀请','The 【受邀活动】 you described sounds enjoyable. Unfortunately, I cannot join you 【时间】 because 【原因】.'),
 ('体谅对方的安排','I know you have already spent time arranging 【已安排事项】, so I wanted to tell you early.'),
 ('提出下一次参加','If another 【活动】 is planned for 【替代时间】, I would gladly join you.'),
 ('提供其他帮助','For this event, I can still help 【可提供的帮助】.'),
 ('祝愿并保持联系','I hope the group has 【祝愿】. Please send me 【后续分享内容】 when you have time.')
 ],[1,3,1],[0,2,3]),
('S04','回应祝贺＋提供建议',[
 ('回应祝贺并提出建议','Your kind words about 【祝贺事由】 meant a lot to me. As for 【建议主题】, I think 【核心建议】.'),
 ('给出第一步操作','Begin by 【第一步行动】 before 【下一步行动】.'),
 ('给出操作并说明作用','Then 【第二步行动】, which will help you 【预期作用】.'),
 ('安排核对与反馈','Afterwards, check whether 【需要核对的内容】. Keeping a record of 【练习内容】 will make recurring problems easier to notice.'),
 ('提供后续协助','If you send me 【练习材料】, we can discuss a specific difficulty together. A small, regular task should be easier to maintain.')
 ],[1,3,1],[0,2,4]),
('S05','推荐选择＋说明理由',[
 ('明确推荐二选一','For the kind of 【需求】 you have in mind, I would choose 【推荐项】 over 【另一选项】.'),
 ('对应对方兴趣','You said you wanted to 【对方目标】, and 【推荐对象】 fits that interest closely.'),
 ('说明具体特色','You can 【特色活动一】 and then 【特色活动二】.'),
 ('解释特色带来的收获','This gives you a chance to 【实际收获】, even if 【现实限制】.'),
 ('给出第二个理由','Another advantage is 【第二个优点】, which would allow you to 【进一步收获】.'),
 ('补充提醒与协助','Remember to 【实用提醒】. I can help you check 【所需信息】 if you decide to 【决定的行动】.')
 ],[2,3,1],[0,3,5]),
('S06','道歉＋具体补救',[
 ('承认失误并致歉','I have just discovered that 【失误情况】. I should have 【本应完成的动作】, and I am sorry that you now have to 【承担的影响】.'),
 ('简述原因','This happened because 【具体原因】.'),
 ('提出补救方案','To put this right, I will 【补救行动】 by 【完成时间】 and cover 【相关费用】 myself.'),
 ('确认补救所需信息','Could you confirm 【所需信息】 before I arrange 【后续事项】?'),
 ('承诺告知进展','Once 【完成条件】, I will send you 【进展凭证】. I realize that the delay may affect your work and will 【履行承诺】.')
 ],[1,3,1],[0,2,4]),
('S07','感谢分享＋询问细节',[
 ('感谢分享并具体欣赏','Many thanks for sharing 【分享内容】. I especially enjoyed 【具体细节】.'),
 ('说明具体感受','Seeing 【画面或行为】 made me feel 【感受】.'),
 ('说明询问的目的','I would like to understand how 【想了解的事项】, because 【询问原因】.'),
 ('提出两个具体问题','How did you 【问题一】? I am also curious about 【问题二】.'),
 ('说明细节的用途','These details would help us 【实际用途】.'),
 ('请求材料并安排后续交流','If you have 【相关材料】, could you share it with me? I would love to show you 【后续交流内容】.')
 ],[2,3,1],[0,3,5]),
('S08','投诉＋解决要求',[
 ('报告产品问题','The 【产品】 delivered 【收货时间】 does not work reliably. It 【可观察的故障】.'),
 ('交代已尝试的检查','I have checked 【检查项目】 and tried 【其他办法】, but the problem remains.'),
 ('说明故障影响','I bought it for 【预定用途】, so this fault makes it unusable for its intended purpose.'),
 ('提出解决要求','Please arrange 【解决方案】 and explain how I should 【配合步骤】.'),
 ('提出费用诉求','As the problem appeared immediately after delivery, I also ask that your store 【费用处理要求】.'),
 ('提供订单信息并请求回复','My order number is 【订单号】. Please confirm the next steps within 【回复期限】 so that I can 【后续行动】.')
 ],[2,3,1],[0,3,5]),
('S09','咨询资格＋确认要求',[
 ('说明咨询项目','The 【项目】 advertised on 【渠道】 interests me, particularly 【吸引之处】. Before making an application, I need to clarify two points about the requirements.'),
 ('询问资格','Does the 【项目】 accept 【申请人类型】?'),
 ('说明自身情况','I have little experience with 【欠缺经验的方面】, but I am willing to complete some preparation beforehand.'),
 ('询问第二项要求','I would also like to know whether 【需要确认的安排】. This will affect 【受到影响的事项】.'),
 ('请求资料并说明用途','Could you send me the relevant guidance or direct me to a page that explains these matters? Your advice would help me decide whether to 【下一步行动】.')
 ],[1,3,1],[1,3,4]),
('S10','请求帮助＋说明工作量',[
 ('交代项目与求助事项','I am preparing a student project about 【项目主题】 and need some advice on 【求助事项】.'),
 ('说明与对方的联系','Your 【课程或建议】 gave me the idea for this project.'),
 ('提出具体请求','Would you be able to 【请求的行动】 before we begin 【下一步工作】?'),
 ('说明反馈重点','I particularly need to know whether 【重点一】 and whether 【重点二】.'),
 ('限定工作量与发送时间','The draft contains 【材料规模】, so I hope the review would take only a short time. I can send it at a time convenient for you.'),
 ('给出灵活时间安排','We hope to begin 【计划时间】, but I can adjust the schedule around your availability. Any brief comments would help us 【预期作用】.')
 ],[2,3,1],[2,3,5]),
('S11','申请岗位＋说明资格',[
 ('提出岗位申请','Please consider my application for the 【岗位】 at 【机构或活动】. I am 【身份】 and can 【相关能力】.'),
 ('介绍相关经验','Last term, I 【相关经历】. That experience taught me to 【获得的能力】.'),
 ('说明可以承担的职责','For 【活动或项目】, I could 【具体职责】. I am available for 【可参加的环节】.'),
 ('表达愿意接受选拔','I would welcome 【面试或试做任务】 if that helps your selection. My contact details are included in 【联系方式载体】.')
 ],[1,2,1],[0,1,3]),
('S12','辞职＋感谢与交接',[
 ('明确离职及时间','I need to leave 【岗位】, with my final working day proposed as 【离职日期】. This is because 【具体原因】.'),
 ('感谢工作收获','Working with 【团队】 has taught me how to 【工作收获】. I am grateful for the patient guidance I have received.'),
 ('安排完成任务与交接','Before leaving, I will finish 【现有任务】 and prepare 【交接材料】. I can also 【交接协助】.'),
 ('征询交接安排','Would this handover arrangement work for you? I want to make the change as easy as possible for the team.')
 ],[1,2,1],[0,2,3]),
('S13','祝贺＋准备建议',[
 ('表达祝贺','Congratulations on 【好消息】! You worked hard for this opportunity, and I am excited to hear that 【具体消息】.'),
 ('提出准备建议并说明作用','Before you 【进入新阶段】, it may help to 【建议一】. This will 【具体作用】.'),
 ('补充第二项建议','I would also suggest 【建议二】. Knowing this could 【预期收益】.'),
 ('祝愿并提供帮助','You have an exciting few months ahead. If you want someone to check 【准备材料】, I would enjoy going through it with you.')
 ],[1,2,1],[0,1,2]),
('S14','提出方案＋征求意见',[
 ('提出调查切入点','For our survey of 【调查主题】, I suggest starting with 【调查对象或地点】.'),
 ('解释方案的理由','This would give us a useful range of responses because 【理由】.'),
 ('说明方法与调查内容','We could 【调查方法及时间安排】. The questions should cover 【调查内容】.'),
 ('安排双方分工','I can 【我方任务】, while you could 【对方任务】. We should 【注意事项】.'),
 ('征求意见并共同确定安排','Does this approach seem manageable to you? Please suggest any changes, especially to 【重点征询方面】, before we settle the schedule together.')
 ],[2,2,1],[0,3,4]),
('S15','招募通知',[
 ('说明招募与工作内容','【发布机构】 needs student volunteers to 【服务任务】 during 【活动】. The work involves 【具体职责】.'),
 ('列出申请条件与培训','Applicants should be 【能力要求】 and able to attend 【培训安排】.'),
 ('区分经验与必要条件','【相关经验】 is useful but is not required, as 【支持材料】 will be provided.'),
 ('说明时间要求','Volunteers should be available for 【时间承诺】.'),
 ('交代申请方式与后续选拔','To apply, send 【申请材料】 to 【报名渠道】 by 【截止日期】. Shortlisted students will receive details of 【选拔环节】.')
 ],[1,3,1],[0,1,4]),
('S16','活动通知',[
 ('交代活动时间地点','【活动】 will take place at 【地点】 on 【日期】, between 【开始时间】 and 【结束时间】.'),
 ('说明携带物品','Students can bring 【所需物品及要求】.'),
 ('说明参与方式','Participants will 【具体参与方式】.'),
 ('交代准备要求与限制','Please 【准备事项】. 【限制内容】 will not be accepted because 【限制理由】.'),
 ('交代报名方式','Register at 【报名渠道】 by 【截止日期】 if you wish to 【参加事项】.'),
 ('说明无需登记的参与方式','Visitors who only want to 【无需登记的活动】 may come without registering. Bring 【所需物品】.')
 ],[2,2,2],[0,3,4]),
]

BIG = [
('B01','静态占比',[
 ('指出最大项','【最大项】 is the leading choice in this survey of 【调查主题及人群】.'),
 ('比较主要比例','It receives 【比例一】 of responses, against 【比例二】 for 【第二项】 and 【比例三】 for 【第三项】.'),
 ('说明首尾差距','The difference between the first and last options is 【差值】 percentage points.'),
 ('提出可能原因并展开','One possible explanation concerns 【影响因素】. It can make 【选择或行为】 more attractive by 【具体机制】.'),
 ('保留另一选项的合理性','For those who 【另一类需求】, however, 【另一选项】 may offer 【相应优势】.'),
 ('从需求提出改进','For 【行动主体】, the useful question is how to support 【实际需求】. They could 【具体措施】 so that 【预期效果】.'),
 ('评价具体措施','Providing 【实际支持】 seems more useful than 【空泛做法】.')
 ],[3,2,2],[1,3,5]),
('B02','静态多选调查',[
 ('指出两项主要收获','【收获一】 and 【收获二】 stand out in the responses about 【活动】.'),
 ('比较多选比例','They are mentioned by 【比例一】 and 【比例二】 of participants respectively, whereas 【其他收获】 receives 【比例三】.'),
 ('说明多选比例重叠','Since respondents could select several benefits, the percentages describe overlapping experiences rather than separate shares of a whole.'),
 ('解释首要收获','The prominence of 【首要收获】 is understandable. Through 【活动环节】, participants can 【实际收益】.'),
 ('说明相关收益与次要项价值','Such experiences may explain why 【第二项收获】 receives considerable attention alongside 【第一项收获】. 【其他收获】 remains a benefit, even though fewer respondents identify it.'),
 ('提出活动改进','The findings suggest a useful direction for 【后续活动】: combine 【环节一】 with 【环节二】.'),
 ('评价活动效果','Evaluation should examine what participants actually gain, rather than judge 【活动】 only by the size of its audience.')
 ],[3,2,2],[1,3,5]),
('B03','单项时间变化',[
 ('比较起点与终点','【指标】 reached 【终值及单位】 in 【终年】, compared with 【初值及单位】 in 【起年】.'),
 ('补充中间观测点','The intermediate figure of 【中间值】 in 【中间年】 shows that 【变化特征】.'),
 ('概括总体变化','Overall, the final value was 【倍数】 times its initial level.'),
 ('提出可能影响因素','Several developments might account for 【变化现象】. 【影响因素一】 may allow people to 【行为一】, while 【影响因素二】 could encourage them to 【行为二】.'),
 ('谨慎说明原因','These are plausible explanations rather than facts established by the figures.'),
 ('作有条件的评价并给措施','The rise is encouraging if it reflects 【有益条件】. 【行动主体】 could build on it by 【改进措施】.'),
 ('强调质量的价值','Improving the quality of 【关注对象】 would give this numerical growth greater practical value.')
 ],[3,2,2],[0,3,5]),
('B04','双项反向变化',[
 ('概括相反方向','【系列A】 gained ground between the two survey years, while 【系列B】 moved in the opposite direction.'),
 ('报告上升项','From 【起年】 to 【终年】, the proportion of 【A对应群体】 went from 【A初值】 to 【A终值】.'),
 ('报告下降项与末年差距','The corresponding 【B指标】 dropped from 【B初值】 to 【B终值】, leaving 【A】 ahead by 【差值】 percentage points in the final year.'),
 ('提出相对便利性的解释','Changes in the relative convenience of these options could be relevant. 【因素一】 may encourage 【行为一】, whereas 【因素二】 can make 【行为二】 less attractive.'),
 ('限定数据能够证明的范围','The chart supports a comparison of 【现象】, without proving that 【因果结论】.'),
 ('指出改进方向','For 【行动主体】, the results offer a reason to examine 【服务或措施】. They could 【具体行动】 to 【预期效果】.'),
 ('兼顾不同情况','【另一种选择】 may still be necessary for 【特定情况】, so improvements should account for different circumstances.')
 ],[3,2,2],[0,2,5]),
('B05','不同群体的静态对比',[
 ('说明群体差异','【指标】 differs noticeably across the three 【群体总称】.'),
 ('列出三组数值','The figure for 【群体A】 is 【A值】, compared with 【B值】 for 【群体B】 and 【C值】 for 【群体C】.'),
 ('说明群体差距','This creates a gap of 【差值】 percentage points between the first and third groups.'),
 ('提出群体差异的原因','Different 【群体条件】 may help explain the pattern. Those facing 【具体限制】 might find it harder to 【相关行为】.'),
 ('补充另一种可能','【群体】 may also have more access to 【资源】. Yet these possibilities require further evidence.'),
 ('先了解障碍再提出措施','A useful response would be to ask 【人群】 what prevents them from 【相关行动】. 【行动主体】 could then 【具体措施】.'),
 ('明确改进目标','The aim should be to remove practical barriers for each group and help them 【实际目标】.')
 ],[3,2,2],[1,3,5]),
('B06','表格总量与单位平均值',[
 ('比较总量与平均值','【对象A】 records a larger total for 【总量指标】, but 【对象B】 has a higher average per 【单位】.'),
 ('给出总量与分母','The table gives A 【A总量】 across 【A分母】 and B 【B总量】 across 【B分母】.'),
 ('报告计算结果','Dividing 【总量指标】 by 【分母指标】 produces averages of 【A平均值】 and 【B平均值】 respectively.'),
 ('解释指标区别','This distinction matters when assessing 【评价对象】. A larger 【分母指标】 may spread 【总量对象】 across 【范围】.'),
 ('说明单一指标的局限','An average cannot reveal 【隐藏的差异】. Neither 【指标一】 nor 【指标二】 is sufficient to measure 【质量或效果】.'),
 ('建议采用多项指标','【行动主体】 could 【核查行动】 before 【作出决定】. They should also consider 【其他因素】.'),
 ('比较多维评价与单一排名','Decisions based on several relevant measures would be more useful than 【单指标排名做法】.')
 ],[3,2,2],[0,2,4]),
('B07','两期构成变化',[
 ('指出比重增加项','【增加项】 occupies a larger place in 【调查主题】 in the later chart.'),
 ('比较两个变化项','Its share is 【增加项终值】 in 【终年】, up from 【增加项初值】 in 【起年】, while 【下降项】 moves from 【下降项初值】 to 【下降项终值】.'),
 ('报告保持项与领先差距','The share for 【保持项】 remains at 【比例】. 【最大项】 is still the largest category, although its lead over 【另一项】 narrows from 【初期差距】 to 【末期差距】 percentage points.'),
 ('提出不同选择动机','The shift may reflect more than one consideration. Some 【人群】 could be seeking 【目标一】; others may want 【目标二】.'),
 ('说明占比与人数的界限','The charts do not provide 【缺少的总量】, so 【占比变化】 should not be treated as proof that 【绝对数量结论】.'),
 ('提供选择指导','【行动主体】 could respond with guidance that presents 【不同路径】 realistically. Advice about 【指导内容】 would help 【人群】 choose with better information.'),
 ('关注选择质量','The quality of their decisions matters alongside the distribution of 【分类对象】.')
 ],[3,2,2],[1,3,5]),
('B08','图画行为对比',[
 ('描述共同情境与不同行为','【人物】 face 【共同情境】, but their immediate actions differ. One 【行为A】, whereas the other 【行为B】.'),
 ('从对比引出主题','The contrast draws attention to a familiar difficulty: 【主题】.'),
 ('解释做法的作用','【做法】 can make 【困难】 easier to handle by 【具体机制】.'),
 ('与另一行为进行比较','【对照行为】, by comparison, may leave 【原有问题】 unresolved.'),
 ('限定观点避免绝对化','This does not mean that 【应避免的绝对化理解】. Rather, 【准确观点】.'),
 ('给出具体行动','【行动主体】 can apply this idea by 【具体行动】, such as 【具体例子】.'),
 ('补充外部支持','【支持者】 can support them by 【支持办法】. Progress becomes more manageable when 【必要条件】.')
 ],[2,3,2],[0,2,5]),
]
