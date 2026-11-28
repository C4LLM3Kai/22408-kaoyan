"""Original Part B content. All numerical scenarios below are invented exercises."""
BIG = [
dict(id='B01',title='静态占比：先比较，再解释选择',tag='单年饼图／互斥分类柱状图',
prompt='自拟训练：某校学生最常使用的学习空间，图书馆46%、宿舍32%、自习室22%。描述并解读结果，给出评论，约150词。三类互斥，合计100%。',
body=[
'Library study is the leading choice in this survey of students’ usual study locations. It receives 46% of responses, against 32% for dormitories and 22% for study rooms. The difference between the first and last options is 24 percentage points, although neither of them represents a majority.',
'One possible explanation concerns the conditions for concentrated work. A quiet library separates study from everyday distractions, while access to reference books can make difficult assignments more manageable. Dormitories, however, require no journey and may suit shorter tasks. These considerations could help explain the distribution, but the survey alone cannot establish why individual students choose a particular location.',
'For the university, the useful question is how to support different study needs. Extending library opening hours would serve its many users, while improving shared study rooms could offer a practical alternative. Giving students workable choices seems more useful than promoting one location for everybody.'
],
cn=[
'在这项学生常用学习地点调查中，图书馆最受欢迎，获得46%的选择，宿舍和自习室分别为32%和22%。首尾相差24个百分点，但这两项均未超过半数。',
'一种可能的解释是专心学习所需的环境。安静的图书馆能让学习远离日常干扰，参考书也可能帮助学生完成较难的作业。不过，宿舍无需出行，可能适合较短的任务。这些考虑可能解释这种分布，但调查本身无法确定个人选择某个地点的原因。',
'对学校来说，有价值的问题是怎样支持不同的学习需要。延长图书馆开放时间可以服务其众多使用者，改善公共自习室也能提供切实可行的替代选择。提供可用的选择比向所有人推广同一地点更有帮助。'
],
slots=[('Library study','【最大项：名词短语】'),('students’ usual study locations','【调查主题及人群：名词短语】'),('46%','【最大值】'),('32%','【第二值】'),('22%','【最小值】'),('dormitories','【第二项：复数名词】'),('study rooms','【第三项：复数名词】'),('24 percentage points','【首尾差：百分点】'),('neither of them represents a majority','【数据概括：完整从句】'),('the conditions for concentrated work','【可能因素：名词短语】'),('A quiet library separates study from everyday distractions, while access to reference books can make difficult assignments more manageable','【因素如何影响选择：完整句】'),('Dormitories, however, require no journey and may suit shorter tasks','【另一选项的合理性：完整句】'),('the university','【行动主体】'),('different study needs','【实际需求】'),('Extending library opening hours would serve its many users, while improving shared study rooms could offer a practical alternative','【两项相关措施：完整句】'),('promoting one location for everybody','【应避免的单一做法：doing短语】')],
notes=['46%是最大项，但不是majority；最大项可称leading choice，超过50%才能称多数。','三个选项必须互斥才能写总和；本例不凭最大项推断所有学生的偏好。','第二段把环境与选择联系起来；原因用possible、could表达推测。'],
calibration=['内容：对象、三项比例与24个百分点均对应训练题，描述之外有解释和评论。','语言：against、although、while形成自然比较；简单句与从句配合，避免夸大。','组织：分布→可能机制→学校可采取的行动，结尾没有无依据的增长预测。']),
dict(id='B02',title='静态多选：解释收益，避免凑成百分百',tag='目的／原因／收获调查，可多选',
prompt='自拟训练：学生参加校园园艺活动的收获，可多选。减轻压力68%、学到种植知识61%、结识朋友35%。约150词。',
body=[
'Stress relief and gardening knowledge stand out in the responses about a campus gardening program. They are mentioned by 68% and 61% of participants respectively, whereas meeting friends receives 35%. Since respondents could select several benefits, the percentages describe overlapping experiences rather than separate shares of a whole.',
'The prominence of stress relief is understandable. Working with plants gives students a break from screens and offers visible results beyond examination scores. Learning how plants grow can also turn an ordinary campus space into a place for exploration. Such experiences may explain why practical knowledge receives considerable attention alongside relaxation. Friendship remains a benefit, even though fewer respondents identify it.',
'The findings suggest a useful direction for future sessions: combine simple gardening tasks with brief explanations from an instructor. Small group assignments could also encourage conversation. Evaluation should examine what participants actually gain, rather than judge the program only by the size of its audience.'
],
cn=['减轻压力和园艺知识在校园园艺活动收获调查中最突出，分别有68%和61%的参与者提及，结识朋友为35%。由于可以多选，这些比例反映的是有重叠的体验，不是一个整体中互不重叠的份额。','减压最受关注是可以理解的。照料植物让学生暂离屏幕，并得到考试分数以外的可见成果。了解植物生长也能让普通校园空间成为探索场所。这可能说明，实用知识为何与放松一样受到关注。交友仍是一项收获，只是提及它的人更少。','未来活动可把简单园艺任务与教师简短讲解结合起来，小组任务还能促进交流。评价应关注参与者实际获得了什么，而非只看观众规模。'],
slots=[('Stress relief and gardening knowledge','【两项突出收获：并列名词】'),('a campus gardening program','【活动：名词短语】'),('68%','【比例一】'),('61%','【比例二】'),('meeting friends','【其他收获：doing短语】'),('35%','【比例三】'),('stress relief','【首要收获】'),('Working with plants gives students a break from screens and offers visible results beyond examination scores','【具体机制一：完整句】'),('Learning how plants grow can also turn an ordinary campus space into a place for exploration','【具体机制二：完整句】'),('practical knowledge','【第二项收获】'),('relaxation','【第一项收获的同义表达】'),('Friendship','【其他收获的同义表达】'),('combine simple gardening tasks with brief explanations from an instructor','【活动改进：动词原形短语】'),('Small group assignments could also encourage conversation','【补充措施：完整句】'),('the program','【被评价的活动】')],
notes=['只有题目明确可多选，才保留第一段末句；若未说明，直接描述各比例，不自行断言调查规则。','不能把68%与61%相加后称为129%的参与者；同一人可能同时选择两项。','比例低不等于“没有价值”；第三项用让步补充，评论更稳妥。'],
calibration=['内容：两个高值及一个对比值准确，交代多选，不误算整体。','语言：被动表达、since原因从句和even though让步从句各有用途。','组织：由两个主要收获展开机制，措施对应教学与交流，评论紧扣活动。']),
dict(id='B03',title='单项时间变化：起终点与变化形态',tag='有年份的单系列柱状图／折线图',
prompt='自拟训练：某市公共图书馆年度到访量，2020年120万人次、2022年180万人次、2024年300万人次。约150词。',
body=[
'Annual visits to public libraries in the city reached 3 million in 2024, compared with 1.2 million in 2020. The intermediate figure of 1.8 million in 2022 shows that the increase was larger during the second half of the period. Overall, visits became two and a half times their initial level.',
'Several developments might account for the stronger demand. Longer opening hours can make library visits possible for people who work during the day. A wider range of services, including children’s reading sessions and quiet work areas, may attract visitors with different purposes. These are plausible explanations rather than facts established by the figures. Nor do additional visits necessarily mean that the number of individual readers increased equally quickly.',
'The rise is encouraging if it reflects useful, accessible services. Libraries could build on it by checking which services people use and where queues develop. Improving the quality of each visit would give this numerical growth greater practical value.'
],
cn=['该市公共图书馆年到访量在2024年达到300万人次，2020年为120万人次。2022年的180万人次表明，后半段增加得更多。总体上，到访量达到最初水平的2.5倍。','若干变化可能解释需求增强。延长开放时间可方便白天上班的人到访。儿童阅读和安静办公区等服务可能吸引不同目的的访客。这些是合理解释，并非数字已经证明的事实。增加的到访人次也不一定意味着独立读者人数同样快速增长。','如果增长反映了有用且便利的服务，这一变化值得肯定。图书馆可调查哪些服务被使用、哪里出现排队，进一步改进。提高每次到访的质量，才能使数量增长具有更大实际价值。'],
slots=[('Annual visits to public libraries in the city','【年度指标及对象】'),('3 million','【终值及单位】'),('2024','【终年】'),('1.2 million','【初值及单位】'),('2020','【起年】'),('1.8 million','【中间值及单位】'),('2022','【中间年】'),('the increase was larger during the second half of the period','【变化特征：完整从句】'),('visits became two and a half times their initial level','【核算后的总体变化：完整从句】'),('Longer opening hours can make library visits possible for people who work during the day','【可能机制一：完整句】'),('A wider range of services, including children’s reading sessions and quiet work areas, may attract visitors with different purposes','【可能机制二：完整句】'),('additional visits necessarily mean that the number of individual readers increased equally quickly','【应避免的过度推断：动词原形开头】'),('useful, accessible services','【增长有价值的前提】'),('Libraries','【行动主体：复数】'),('checking which services people use and where queues develop','【具体措施：doing短语】'),('each visit','【质量关注点】')],
notes=['120万→300万：终值是初值2.5倍；增加了180万，即增长150%，三种说法分清。','只给三个观测点，可以比较区间增量；不能写每年都匀速增长。','visits指到访人次，不自动等于visitors或不同读者人数。'],
calibration=['内容：起终点、中间点与区间特征都有依据，人数和人次分开。','语言：compared with、including、if等让数值与评论衔接自然。','组织：先给结论性终值，再解释变化；措施关注服务质量，避免只赞扬数字。']),
dict(id='B04',title='双项时间变化：方向与差距',tag='两条线／两组时间序列',
prompt='自拟训练：某市居民主要通勤方式，2020—2024年，公交占比28%→44%，私家车52%→38%。不提供中间年份。约150词。',
body=[
'Bus use gained ground between the two survey years, while car use moved in the opposite direction. From 2020 to 2024, the proportion of commuters primarily travelling by bus went from 28% to 44%. The corresponding car figure dropped from 52% to 38%, leaving buses ahead by 6 percentage points in the final year.',
'Changes in the relative convenience of these options could be relevant. More direct bus routes may shorten journeys, whereas parking difficulties can make driving less attractive. However, the chart contains no information about routes, prices or individual decisions. It therefore supports a comparison of travel patterns, without proving that particular drivers switched to buses.',
'For transport planners, the results offer a reason to examine service quality. Reliable arrival times and comfortable transfers could help retain bus passengers. Car access may still be necessary for some journeys, so improvements should account for different circumstances. A balanced network would make everyday travel easier for more residents.'
],
cn=['在两次调查年份之间，公交使用增加，私家车使用朝相反方向变化。2020至2024年，主要乘公交通勤者的比例从28%变为44%，私家车从52%降至38%。最终公交高出6个百分点。','两种方式相对便利程度的变化可能相关。更直接的线路可能缩短行程，停车困难可能降低驾车吸引力。但图中没有线路、价格或个人决策信息，因此能比较出行模式，不能证明特定驾驶者转乘了公交。','这些结果提示规划者关注服务质量。可靠到站时间和便利换乘有助于留住乘客。部分行程仍可能需要汽车，因此改进应考虑不同情况。均衡的交通网络能让更多居民出行更方便。'],
slots=[('Bus use','【系列A：名词短语】'),('car use','【系列B：名词短语】'),('2020','【起年】'),('2024','【终年】'),('commuters primarily travelling by bus','【系列A对应人群】'),('28%','【A初值】'),('44%','【A终值】'),('car figure','【B指标】'),('52%','【B初值】'),('38%','【B终值】'),('buses','【末年领先者：复数名词】'),('6 percentage points','【末年差值】'),('More direct bus routes may shorten journeys, whereas parking difficulties can make driving less attractive','【两个可能机制：完整句】'),('routes, prices or individual decisions','【图中未提供的因素】'),('travel patterns','【可比较的现象】'),('particular drivers switched to buses','【不能证明的结论：完整从句】'),('transport planners','【行动主体】'),('Reliable arrival times and comfortable transfers could help retain bus passengers','【具体措施及效果：完整句】'),('Car access may still be necessary for some journeys','【合理限制：完整句】'),('A balanced network would make everyday travel easier for more residents','【相关目标：完整句】')],
notes=['A增加16个百分点，B减少14个百分点；两者没有一一对应关系。','只给起终年不能定位交叉年份，不写某年发生超越。','“此消彼长”不证明同一批人转换；相关变化不等于个人转移。'],
calibration=['内容：两条方向、四个数值和最终差距准确，未编造中间轨迹。','语言：while、whereas和without proving连接不同层次的信息。','组织：双项比较→可能的便利性因素→有条件的交通改进。']),
dict(id='B05',title='不同群体对比：差异不写成趋势',tag='年龄／年级／城乡分组柱状图',
prompt='自拟训练：一次调查中，每周参加运动的学生比例，一年级72%、二年级60%、三年级48%。各年级为不同群体。约150词。',
body=[
'Weekly exercise participation differs noticeably across the three student groups. The first year group records 72%, the second year group 60%, and the third year group 48%. This creates a gap of 24 percentage points between the first and third groups. The survey compares separate groups at one time; it does not follow the same students through college.',
'Different academic demands may help explain the pattern. Students facing major examinations or internship applications might find regular exercise harder to arrange. Earlier groups may also have more scheduled sports classes. Yet these possibilities require further evidence, and year of study alone cannot tell us how much free time each student has.',
'A useful response would be to ask students what prevents them from exercising. Short sessions near teaching buildings could reduce travel time, while flexible booking would accommodate changing timetables. The aim should be to remove practical barriers for each group and help students maintain an activity they can realistically continue.'
],
cn=['三个学生群体的每周运动参与率有明显差异。一年级72%，二年级60%，三年级48%，首尾相差24个百分点。调查是在同一时间比较不同群体，并非追踪同一批学生的大学经历。','不同学业要求可能解释这种分布。面临重要考试或实习申请的学生可能更难安排规律运动；低年级也可能有更多体育课。但这些可能性需要进一步证据，仅凭年级无法知道每名学生有多少空闲时间。','可先询问妨碍学生运动的因素。教学楼附近的短时运动项目可减少路程，灵活预约可适应变化的课表。目标是为各群体消除实际障碍，帮助他们保持能持续的活动。'],
slots=[('Weekly exercise participation','【调查指标】'),('student groups','【群体总称】'),('first year group','【群体A】'),('72%','【A值】'),('second year group','【群体B】'),('60%','【B值】'),('third year group','【群体C】'),('48%','【C值】'),('24 percentage points','【差值】'),('college','【所属情境】'),('Different academic demands','【可能因素：复数名词】'),('Students facing major examinations or internship applications might find regular exercise harder to arrange','【因素作用机制：完整句】'),('Earlier groups may also have more scheduled sports classes','【另一种可能：完整句】'),('year of study alone cannot tell us how much free time each student has','【解释限制：完整从句】'),('ask students what prevents them from exercising','【调查措施：动词原形短语】'),('Short sessions near teaching buildings could reduce travel time, while flexible booking would accommodate changing timetables','【改进措施：完整句】'),('maintain an activity they can realistically continue','【最终目标：动词原形短语】')],
notes=['同一时点的三个年级不是三个年份；不得写运动率“逐年下降”。','不要据群体数据评判某个人懒惰；原因可提出，但不能当作既定事实。','套用城乡或年龄组时，修改群体身份、原因机制及措施，不能只换数字。'],
calibration=['内容：群体与指标清楚，明确横向比较，避免误写动态变化。','语言：分词后置修饰、what从句及while对照都服务于具体意思。','组织：差距→可能约束→调查障碍与消除障碍，论证闭合。']),
dict(id='B06',title='多指标表格：数量与效率分开比较',tag='表格／双单位／规模与人均值',
prompt='自拟训练：两家图书馆月数据。甲馆到访9000人次、开放300小时；乙馆到访6000人次、开放150小时。可据此计算平均每开放小时到访量。约150词。',
body=[
'Library A attracts more monthly visits, but Library B receives more visits per opening hour. The table gives A 9,000 visits across 300 hours and B 6,000 visits across 150 hours. Dividing visits by hours produces averages of 30 and 40 respectively. Thus, the institution with the larger total does not have the higher hourly average.',
'This distinction matters when assessing service demand. Longer hours may spread visits across a wider period, making the building less crowded at some times. A shorter schedule, meanwhile, may concentrate demand. These interpretations remain tentative because an average cannot reveal the busiest hours or differences in building capacity. Neither total visits nor an hourly figure is sufficient to measure service quality.',
'The two libraries could examine hourly records before adjusting their schedules. They should also consider seating, staffing and readers’ experiences. Decisions based on several relevant measures would be more useful than ranking the libraries by a single impressive number.'
],
cn=['甲馆每月到访更多，但乙馆每开放小时到访量更高。甲馆9000人次、开放300小时，乙馆6000人次、开放150小时。相除得到平均值30和40，因此总量大的机构并不具有更高的小时平均量。','评价服务需求时，这一区别很重要。较长的开放时间可能分散到访，使部分时段不那么拥挤；较短的开放时间可能集中需求。这些解释仍需谨慎，因为平均值无法揭示高峰时段或建筑容量差异。总到访量和小时指标都不足以衡量服务质量。','两馆可以先分析逐时记录再调整安排，同时考虑座位、人员和读者体验。根据多个相关指标决策，比仅凭一个显眼数字排名更有用。'],
slots=[('Library A','【对象A】'),('Library B','【对象B】'),('monthly visits','【规模指标】'),('visits per opening hour','【计算指标】'),('9,000','【A规模值】'),('300','【A分母值】'),('6,000','【B规模值】'),('150','【B分母值】'),('30 and 40','【A与B计算结果】'),('service demand','【评价对象】'),('Longer hours may spread visits across a wider period, making the building less crowded at some times','【指标差异的可能机制：完整句】'),('A shorter schedule, meanwhile, may concentrate demand','【对照机制：完整句】'),('the busiest hours or differences in building capacity','【平均值未能揭示的信息】'),('total visits nor an hourly figure','【指标一】 nor 【指标二】'),('service quality','【不能直接推断的质量】'),('two libraries','【行动主体】'),('examine hourly records before adjusting their schedules','【具体措施：动词原形短语】'),('seating, staffing and readers’ experiences','【补充评价因素】'),('ranking the libraries by a single impressive number','【单指标做法：doing短语】')],
notes=['仅在题目数据允许且计算有意义时，才使用相除得到的新指标；不会算就写原值对比。','9000÷300=30，6000÷150=40；单位均为visits per opening hour。','平均小时到访量不是座位利用率，也不直接等于服务效率或质量。'],
calibration=['内容：两种原始单位与派生指标分清，计算可复核。','语言：but、thus、because等把“总量与均值”的区别说清楚。','组织：反差→指标含义及边界→多维评价，评论回应表格本身。']),
dict(id='B07',title='两期结构对比：比例变化与总量边界',tag='两个年份的饼图／构成变化',
prompt='自拟训练：某校毕业生去向。2021年就业60%、继续学习25%、其他15%；2025年就业48%、继续学习37%、其他15%。未给毕业生总人数。约150词。',
body=[
'Further study occupies a larger place in graduates’ plans in the later chart. Its share is 37% in 2025, up from 25% in 2021, while employment moves from 60% to 48%. Other destinations remain at 15%. Employment is still the largest category, although its lead over further study narrows from 35 to 11 percentage points.',
'The shift may reflect more than one consideration. Some graduates could be seeking qualifications for their preferred occupations; others may want additional time to develop a clear direction. Employment opportunities may also influence these choices. However, the charts do not provide motives or the total number of graduates, so a falling employment share should not be treated as proof that fewer people found jobs.',
'Universities could respond with guidance that presents both routes realistically. Advice about course demands, career requirements and personal interests would help students choose with better information. The quality of their decisions matters alongside the distribution of destinations.'
],
cn=['后一期图中，继续学习在毕业计划中的比重更大，2025年为37%，2021年为25%；就业从60%变为48%，其他保持15%。就业仍是最大类，但对继续学习的领先从35个百分点缩小到11个百分点。','这种变化可能反映多方面考虑。有些毕业生可能希望获得目标职业需要的资格，有些想多用时间确定方向，就业机会也可能影响选择。但图表未提供动机或毕业生总人数，因此就业占比下降不能证明找到工作的人数减少。','学校可提供如实介绍两条路径的指导，说明课程要求、职业条件与个人兴趣，帮助学生充分了解后再选择。决策质量与去向分布同样值得关注。'],
slots=[('Further study','【占比增加项】'),('graduates’ plans','【调查主题】'),('37%','【增加项终值】'),('2025','【终年】'),('25%','【增加项初值】'),('2021','【起年】'),('employment','【占比下降项】'),('60%','【下降项初值】'),('48%','【下降项终值】'),('Other destinations','【保持项】'),('15%','【保持值】'),('Employment','【仍然最大项】'),('35 to 11 percentage points','【初期差距】 to 【末期差距】'),('Some graduates could be seeking qualifications for their preferred occupations; others may want additional time to develop a clear direction','【两种可能动机：完整句】'),('Employment opportunities','【外部条件】'),('the total number of graduates','【缺少的总量】'),('a falling employment share','【占比变化】'),('fewer people found jobs','【不能推出的数量结论：完整从句】'),('Universities','【行动主体】'),('both routes','【不同选项】'),('course demands, career requirements and personal interests','【指导内容】'),('destinations','【分类对象】')],
notes=['占比下降不等于绝对人数减少；需要两期总人数才能算人数。','60−25=35，48−37=11；差距缩小24个百分点。','37%没有超过48%，不能写继续学习已成为最大去向。'],
calibration=['内容：两期构成、保持项与差距都准确，没有把比例误作人数。','语言：up from、while、although分别表示变化、对比和限制。','组织：结构重排→多种可能考虑→帮助选择，避免价值判断过度。']),
dict(id='B08',title='图画备用：可见行为与现实机制',tag='仅在实际题目给图画时使用',
prompt='自拟训练：一幅图中，两名学生面对同一份难题，一人盯着未动的笔记本，另一人正在写下第一个步骤。解释图意并评论，约150词。本题为适应训练，不是押题。',
body=[
'Two students face the same difficult assignment, but their immediate actions differ. One keeps looking at a notebook without writing, whereas the other has begun to put down a first step. The contrast draws attention to a familiar difficulty: getting started when a task seems larger than our present ability.',
'Beginning with a small action can make uncertainty easier to handle. A written outline shows what we already understand and reveals where help is needed. Waiting for complete confidence, by comparison, may leave the original problem untouched. This does not mean that careful planning is unnecessary. Rather, a modest attempt can provide the information needed for a better plan.',
'Students can apply this idea by setting a short, concrete starting task, such as identifying the main question or drafting one paragraph. Teachers can support them by commenting on early attempts. Progress becomes more manageable when the next action is clear enough to carry out today.'
],
cn=['两名学生面对同样困难的作业，却采取不同的即时行动。一人只看着笔记本没有写，另一人开始写下第一步。这种对比引出了一个常见难题：任务显得超出当前能力时，怎样开始。','小行动能够让不确定性更容易处理。书面提纲能呈现已有理解，暴露需要帮助的地方。相较之下，等待完全自信可能让原问题毫无进展。这并不意味着细致规划没有必要，而是适度尝试能为更好的计划提供信息。','学生可设定简短具体的起步任务，例如明确核心问题或起草一段。教师可对早期尝试给予反馈。下一步清楚到今天就能执行时，进展会更容易实现。'],
slots=[('Two students','【画中人物：复数名词】'),('the same difficult assignment','【共同情境】'),('keeps looking at a notebook without writing','【行为A：第三人称单数动词短语】'),('has begun to put down a first step','【行为B：第三人称单数动词短语】'),('getting started when a task seems larger than our present ability','【主题：doing短语】'),('Beginning with a small action can make uncertainty easier to handle','【主题观点：完整句】'),('A written outline shows what we already understand and reveals where help is needed','【具体机制：完整句】'),('Waiting for complete confidence','【对照行为：doing短语】'),('leave the original problem untouched','【可能结果：动词原形短语】'),('careful planning is unnecessary','【应避免的绝对化理解：完整从句】'),('a modest attempt can provide the information needed for a better plan','【观点边界：完整从句】'),('Students','【行动主体：复数】'),('setting a short, concrete starting task, such as identifying the main question or drafting one paragraph','【行动及例子：doing短语】'),('Teachers can support them by commenting on early attempts','【补充支持：完整句】'),('the next action is clear enough to carry out today','【实现目标的条件：完整从句】')],
notes=['只写看得到的行为；看图无法确认的心理、身份、成功结局不要补成事实。','此模板仅为图画材料备用，不能套到普通统计图上。','把“行动有用”解释成减小不确定性，避免只重复“行动很重要”。'],
calibration=['内容：两种行为构成可见对比；主旨、解释和建议相互一致。','语言：whereas、when、by comparison和rather表达关系，不堆砌格言。','组织：画面→为什么起步有效→具体怎么开始，并保留规划的价值。'])
]

# Context words also need replacement; templates are not topic-word-only essays.
EXTRA_SLOTS = {
 'B01': [('individual students','【调查人群：复数名词】'),('a particular location','【某种选择：名词短语】'),('Giving students workable choices','【期望改善：doing短语】')],
 'B02': [('future sessions','【后续活动／服务】')],
 'B03': [('the stronger demand','【变化现象：名词短语】'),('The rise','【该变化：名词短语】'),('this numerical growth','【该数量变化】')],
 'B05': [('the same students','【同一批被调查者】'),('help students','help 【目标人群：复数名词】')],
 'B06': [('visits','【数量单位】'),('hours','【分母单位】'),('the institution','【机构／对象】'),('hourly average','【单位平均指标】')],
 'B07': [('further study','【增加项简称】'),('students','【决策人群：复数名词】')],
}
for _item in BIG:
    _item['slots'].extend(EXTRA_SLOTS.get(_item['id'], []))
    _item['slots'] = [(v, label.replace('应避免的过度推断：动词原形开头',
      '不能推出的关系：复数主语＋动词原形谓语')) for v,label in _item['slots']]
