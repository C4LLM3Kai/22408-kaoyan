"""Original Part A scenarios; body counts exclude all format elements."""
SMALL = [
dict(id='S01',title='邀请＋介绍活动',tag='invite／introduce the event',salutation='Dear Professor Green,',closing='Yours sincerely,',signature='Li Ming',
prompt='自拟训练：代表读书社邀请Green教授参加校园旧书交流会，介绍活动并说明希望教授承担的角色，约100词。',
body=[
'Our reading club is preparing a book exchange, and we would love to have you join us as a guest speaker. Your experience of helping students read widely would add a useful perspective.',
'We will meet in Room 204 on April 12 at 3 p.m. Students will exchange books, explain their choices and discuss how reading habits develop. A short talk from you about choosing a first book would fit the program well. We can arrange the talk around your availability.',
'Could you tell me by April 5 whether you can attend? I can then send you the detailed schedule and discuss any materials you may need.'
],
cn=['读书社正在筹备旧书交流会，希望邀请您担任演讲嘉宾。您帮助学生广泛阅读的经验能提供有益视角。','活动在4月12日下午3点于204室进行。学生将交换书籍、说明选择并讨论阅读习惯如何形成。您若就怎样选择第一本书作简短分享，会很契合活动。我们可根据您的时间安排发言。','请在4月5日前告知能否参加，便于我发送详细日程并沟通所需材料。'],
slots=[('Our reading club','【主办方】'),('a book exchange','【活动】'),('a guest speaker','【受邀角色】'),('Your experience of helping students read widely would add a useful perspective','【为什么邀请此人：完整句】'),('Room 204','【地点】'),('April 12','【活动日期】'),('3 p.m.','【时间】'),('Students will exchange books, explain their choices and discuss how reading habits develop','【具体活动安排：完整句】'),('choosing a first book','【发言主题：doing短语】'),('the talk','【受邀事项】'),('April 5','【回复期限】'),('the detailed schedule','【后续提供内容】'),('any materials you may need','【可协助事项】')],
notes=['受邀角色要准确：观看、参演、演讲、评委不能混用。','时间地点可在题目允许自拟时补足；题干给定信息优先。','教授用尊称，说明为何请他来；无需用夸张敬语。']),
dict(id='S02',title='接受邀请＋介绍发言内容',tag='accept／introduce key points',salutation='Dear Dr Brown,',closing='Yours sincerely,',signature='Li Ming',
prompt='自拟训练：接受Brown博士的讲座邀请，介绍你关于校园节水的发言要点，并询问设备情况，约100词。',
body=[
'The invitation to speak about saving water on campus sounds excellent, and I can attend the session on May 8. I would be pleased to share some practical ideas with your students.',
'My talk will begin with common examples of water being wasted in daily routines. I will then discuss small changes that students can make in bathrooms and kitchens. To finish, I plan to invite the audience to suggest improvements for our campus. This should keep the session closely connected to their own experience.',
'Could you confirm the availability of a projector? That will help me decide how to present the examples clearly.'
],
cn=['关于校园节水的发言邀请很棒，我可以参加5月8日的活动，也乐意与您的学生分享实用想法。','我将先介绍日常浪费水的常见例子，再讨论学生在浴室和厨房能作出的改变，最后请听众提出校园改进建议，使活动贴近他们自身经历。','请告知现场是否有投影仪，便于我决定怎样清楚呈现例子。'],
slots=[('saving water on campus','【讲座主题：doing短语】'),('May 8','【日期】'),('your students','【听众】'),('common examples of water being wasted in daily routines','【要点一：名词短语】'),('small changes that students can make in bathrooms and kitchens','【要点二：名词短语】'),('invite the audience to suggest improvements for our campus','【要点三：动词原形短语】'),('a projector','【所需设备】'),('the examples','【展示内容】')],
notes=['先明确接受，主体要写发言要点，不能整篇只感谢邀请。','设备询问只占一句；若题目要求别的第二任务，替换末段。','将来计划用will或plan to；题干明确日期时照写。']),
dict(id='S03',title='婉拒邀请＋提出替代办法',tag='decline／explain／offer an alternative',salutation='Dear Emma,',closing='Best wishes,',signature='Li Ming',
prompt='自拟训练：朋友Emma邀请你周六参加摄影活动，你因课程实践无法前往。说明原因并提出补充参与办法，约100词。',
body=[
'The photography walk you described sounds enjoyable. Unfortunately, I cannot join the group this Saturday because I have a required fieldwork session that afternoon. The course schedule was confirmed before your invitation arrived.',
'I know you have already spent time arranging the route, so I wanted to tell you early. If another walk is planned for next month, I would gladly join you. For this event, I can still help prepare a short guide to the old buildings along your route and email it to you beforehand.',
'I hope the group has a wonderful afternoon. Please send me a few photographs when you have time.'
],
cn=['你描述的摄影漫步很有趣。可惜周六下午有必修野外实践，我无法同行。课程时间在收到邀请前已经确定。','知道你已花时间安排路线，所以尽早告知。如果下个月再组织，我很愿意参加。本次仍可帮忙准备沿途老建筑的简短介绍，提前发给你。','祝大家下午玩得愉快，有空请分享几张照片。'],
slots=[('photography walk','【受邀活动】'),('this Saturday','【冲突时间】'),('a required fieldwork session that afternoon','【具体原因】'),('The course schedule was confirmed before your invitation arrived','【简短补充说明：完整句】'),('the route','【对方已安排的事项】'),('another walk','【替代活动】'),('next month','【替代时间】'),('prepare a short guide to the old buildings along your route and email it to you beforehand','【补充帮助：动词原形短语】'),('a wonderful afternoon','【祝愿】'),('a few photographs','【后续交流内容】')],
notes=['理由简短可信，不把拒绝写成抱怨；替代办法应能实际执行。','熟人可用Best wishes；正式邀请改用Yours sincerely并调整称呼。','拒绝一项邀请不能写成不愿再交往，保留友善联系。']),
dict(id='S04',title='建议＋具体操作与理由',tag='advise／suggest ways／reply',salutation='Dear Jack,',closing='Best wishes,',signature='Li Ming',
prompt='自拟训练：Jack来信祝贺你比赛获奖，并询问怎样提高英文摘要写作。先回应祝贺，再提供建议，约100词。',
body=[
'Your kind words about the competition meant a lot to me. As for writing English summaries, I think a short routine would be more useful than trying to learn many rules at once.',
'Choose one brief article and identify its main claim before drafting anything. Then write a summary without looking at the original, which will help you avoid copying whole sentences. Compare the two texts afterwards and check whether any essential point is missing. Keeping these drafts together will make recurring problems easier to notice.',
'If you send me one attempt each week, we can discuss a specific difficulty together. A small, regular task should be easier to maintain.'
],
cn=['你对比赛的祝贺让我很感动。关于英文摘要，我认为简短的固定练习比一次学习很多规则更有用。','先选短文，写前确定核心观点；再不看原文写摘要，避免整句照抄。之后对照两篇，检查必要信息是否遗漏。保留草稿更容易发现反复出现的问题。','你若每周发来一次尝试，我们可以一起讨论某个具体困难。小而规律的任务应更容易坚持。'],
slots=[('the competition','【祝贺事由】'),('writing English summaries','【建议主题：doing短语】'),('a short routine would be more useful than trying to learn many rules at once','【核心建议：完整从句】'),('Choose one brief article and identify its main claim before drafting anything','【操作一：祈使句】'),('write a summary without looking at the original','【操作二：动词原形短语】'),('avoid copying whole sentences','【操作二的作用：动词原形短语】'),('Compare the two texts afterwards and check whether any essential point is missing','【操作三：祈使句】'),('Keeping these drafts together will make recurring problems easier to notice','【反馈办法及作用：完整句】'),('one attempt each week','【互动材料与频率】'),('A small, regular task should be easier to maintain','【结语：完整句】')],
notes=['第一任务回应祝贺，第二任务建议占主体；两者都要有有效信息。','建议写“做什么＋怎样做＋有什么用”，比三条空泛口号更具体。','若没有祝贺任务，把首句换成对来信中真实问题的回应。']),
dict(id='S05',title='推荐选择＋匹配对方需求',tag='recommend／choose between／give reasons',salutation='Dear David,',closing='Best wishes,',signature='Li Ming',
prompt='自拟训练：David希望了解本地生活，在民俗工作坊与商业展览之间犹豫。推荐前者并说明理由，约100词。',
body=[
'For the kind of visit you have in mind, I would choose the local craft workshop over the trade exhibition. You said you wanted to understand everyday life here, and the workshop fits that interest closely.',
'Visitors can watch craftspeople make household objects and then try a simple task themselves. This gives you something concrete to discuss with local residents, even if your Chinese is still limited. The group is small, so there should also be time to ask about the objects and their uses.',
'Book a place in advance, as each session has limited seating. I can help you check the available times if you decide to go.'
],
cn=['考虑到你希望的参观方式，我建议选择本地手工工作坊而非商业展。你想理解这里的日常生活，而工作坊很符合这一兴趣。','访客能观看手艺人制作生活用品，并尝试简单任务。即使中文有限，也能有具体内容与当地居民交流。小组人数少，应有机会询问物品及其用途。','每场座位有限，请提前预约。如果你决定前往，我可以帮忙查看可选时段。'],
slots=[('the local craft workshop','【推荐项】'),('the trade exhibition','【另一选项】'),('understand everyday life here','【对方需求：动词原形短语】'),('the workshop','【推荐对象简称】'),('watch craftspeople make household objects and then try a simple task themselves','【具体特色：动词原形短语】'),('local residents','【交流对象】'),('your Chinese is still limited','【对方实际情况：完整从句】'),('The group is small, so there should also be time to ask about the objects and their uses','【第二理由：完整句】'),('Book a place in advance, as each session has limited seating','【实用提醒：完整句】'),('the available times','【可协助查询内容】')],
notes=['理由从对方需求出发，不能只说“著名、有意义、开阔视野”。','二选一要明确推荐哪一个；没有必要贬低另一选项。','推荐书籍、景点、课程时同步改特色、收益与提醒，保留逻辑。']),
dict(id='S06',title='道歉＋承担影响＋具体补救',tag='apologize／explain／suggest a solution',salutation='Dear Ms Taylor,',closing='Yours sincerely,',signature='Li Ming',
prompt='自拟训练：发现误把借用的展览目录带回家，向Taylor女士道歉并安排寄还，约100词。',
body=[
'I have just discovered that the exhibition catalogue you lent me is still in my bag. I should have returned it before leaving, and I am sorry that you now have to wait for it.',
'I packed it with my own books by mistake. To put this right, I will send it by express delivery tomorrow morning and pay the postage myself. The catalogue is undamaged, and I will wrap it carefully. Could you confirm the best delivery address before I arrange the collection?',
'Once it has been dispatched, I will send you the tracking details. I realize that the delay may affect your work and will return it promptly.'
],
cn=['刚发现您借给我的展览目录仍在包里。我本应离开前归还，很抱歉让您等待。','我误把它与自己的书一起打包。明早将用快递寄回并承担邮费。目录完好，我会仔细包装。安排取件前，请确认合适的收件地址。','寄出后我会发送物流信息。我知道延误可能影响您的工作，会尽快归还。'],
slots=[('the exhibition catalogue you lent me','【需要道歉的物品及关系】'),('in my bag','【当前情况】'),('returned it before leaving','【本应完成的动作：过去分词短语】'),('wait for it','【对方承担的影响：动词原形短语】'),('I packed it with my own books by mistake','【简短原因：完整句】'),('send it by express delivery tomorrow morning and pay the postage myself','【补救方案：动词原形短语】'),('The catalogue is undamaged, and I will wrap it carefully','【保障细节：完整句】'),('the best delivery address','【需确认的信息】'),('the collection','【后续安排】'),('dispatched','【处理完成状态：过去分词】'),('the tracking details','【进展凭证】'),('return it promptly','【履行承诺：动词原形短语】')],
notes=['不是每次道歉都用“家庭突发事件”；原因要与具体失误相符。','补救应写何时做、怎样做、谁承担成本；承诺须合理。','若题目规定不写邮寄地址，不填写真实地址；本例只请求对方确认信息。']),
dict(id='S07',title='感谢＋询问细节／回请',tag='thank／ask for more information',salutation='Dear Lucy,',closing='Best wishes,',signature='Li Ming',
prompt='自拟训练：Lucy分享社区修复旧物的视频。感谢她，并询问活动组织方式，约100词。',
body=[
'Many thanks for sharing the video of your community repair day. I especially enjoyed the moment when an old radio started working again. Seeing neighbours share their skills made the event feel warm and welcoming.',
'I would like to understand how the day was organized, because our club is considering a similar activity. How did you find volunteers with the right skills? I am also curious about what happened to objects that could not be repaired. These details would help us plan something realistic rather than simply copy the idea.',
'If you have a short checklist, could you share it with me? I would love to show you our project once it begins.'
],
cn=['非常感谢你分享社区旧物修复日的视频。我尤其喜欢旧收音机重新工作的片段，邻居分享技能的场景温暖友善。','我们社团考虑类似活动，想了解组织方式。你们怎样找到具备相应技能的志愿者？无法修复的物品怎样处理？这些细节能帮助我们制定可行计划，而非简单模仿。','若有简短清单，能否分享？项目开始后，我也很愿意向你介绍。'],
slots=[('your community repair day','【分享内容的主题】'),('the moment when an old radio started working again','【具体喜欢的细节】'),('Seeing neighbours share their skills made the event feel warm and welcoming','【具体感受：完整句】'),('the day was organized','【想了解的方面：完整从句】'),('our club is considering a similar activity','【询问原因：完整从句】'),('find volunteers with the right skills','【问题一：动词原形短语】'),('what happened to objects that could not be repaired','【问题二：间接疑问从句】'),('plan something realistic rather than simply copy the idea','【信息用途：动词原形短语】'),('a short checklist','【希望分享的材料】'),('our project once it begins','【后续交流内容及时间】')],
notes=['首段写感谢与具体欣赏，不虚构视频没有出现的内容；训练题细节为自拟。','两个问题分别指向人手与处置办法，避免反复问“能否告诉我更多”。','感谢一句即可明确传达，余下篇幅用于题目要求的细节与询问。']),
dict(id='S08',title='投诉＋问题证据＋解决要求',tag='complain／request a remedy',salutation='Dear Customer Service Team,',closing='Yours sincerely,',signature='Li Ming',
prompt='自拟训练：网购台灯无法正常使用，向客服说明故障并要求更换，约100词。',
body=[
'The desk lamp delivered yesterday does not work reliably. Although it switches on, the light goes out after about two minutes. I have checked the connection and tried another socket, but the problem remains.',
'I bought the lamp for evening study, so this fault makes it unusable for its intended purpose. Please arrange a replacement and explain how I should return the faulty item. As the problem appeared immediately after delivery, I also ask that your store cover the return postage.',
'My order number is L4826, and photographs of the item are attached. Please confirm the next steps within three working days so that I can arrange the return.'
],
cn=['昨天送达的台灯工作不稳定。虽然能开启，但约两分钟后熄灭。我检查连接并换过插座，问题仍在。','购买是为晚间学习，故障使它无法实现用途。请安排换货并说明故障品如何退回。问题到货后立即出现，也请商店承担退货邮费。','订单号为L4826，附有商品照片。请在三个工作日内确认处理步骤，便于安排退回。'],
slots=[('desk lamp','【产品】'),('yesterday','【收货时间】'),('Although it switches on, the light goes out after about two minutes','【可观察故障：完整句】'),('I have checked the connection and tried another socket, but the problem remains','【已尝试的检查：完整句】'),('evening study','【预定用途】'),('a replacement','【解决要求】'),('return the faulty item','【需对方说明的操作：动词原形短语】'),('cover the return postage','【费用诉求：动词原形短语】'),('L4826','【订单号】'),('photographs of the item','【证明材料】'),('three working days','【合理回复期限】')],
notes=['描述可观察故障，比“质量太差、令人非常失望”更能传达问题。','诉求写清退款、换货或维修；根据题干选择，别同时塞入互相冲突的要求。','本例照片、订单号为训练设定；实际作答可合理自拟，不声称真实已寄材料。'])
]

SMALL += [
dict(id='S09',title='咨询＋明确问题与用途',tag='inquire／ask about requirements',salutation='Dear Course Coordinator,',closing='Yours sincerely,',signature='Li Ming',
prompt='自拟训练：你想报名暑期摄影课程，询问入学条件及器材要求，约100词。',
body=[
'The summer photography course advertised on your website interests me, particularly its emphasis on practical work. Before making an application, I need to clarify two points about the requirements.',
'Does the course accept beginners who have only used a phone camera? I have little experience with professional equipment, but I am willing to complete some preparation beforehand. I would also like to know whether students must bring their own cameras or can borrow equipment during class. This will affect my preparation and the overall cost.',
'Could you send me the relevant guidance or direct me to a page that explains these matters? Your advice would help me decide whether to apply.'
],
cn=['网站上的暑期摄影课程让我感兴趣，尤其是其注重实践。申请前想确认两项要求。','课程是否接受只使用过手机摄影的初学者？我专业设备经验有限，但愿意提前准备。学生必须自带相机，还是能在课上借用？这会影响准备和整体费用。','能否发送相关说明，或指引到解释这些事项的网页？您的建议将帮助我决定是否申请。'],
slots=[('summer photography course','【咨询项目】'),('your website','【获知渠道】'),('its emphasis on practical work','【感兴趣之处】'),('beginners who have only used a phone camera','【资格疑问中的人群】'),('professional equipment','【欠缺经验的方面】'),('whether students must bring their own cameras or can borrow equipment during class','【第二问题：whether从句】'),('my preparation and the overall cost','【信息影响的事项】'),('apply','【获得信息后要作的决定：动词原形】')],
notes=['咨询应让对方能直接回答；身份、疑问及用途清楚即可。','whether引导间接疑问句用陈述语序，不写whether must students...。','别假设官网未提供的信息已确定；需要确认就用问句。']),
dict(id='S10',title='请求帮助＋限定工作量',tag='request assistance／ask for feedback',salutation='Dear Professor Lee,',closing='Yours sincerely,',signature='Li Ming',
prompt='自拟训练：你准备一个社区历史访谈项目，请Lee教授审看访谈提纲，说明需要怎样的帮助和时间安排，约100词。',
body=[
'I am preparing a student project about the history of our neighbourhood and need some advice on interview design. Your seminar on local history gave me the idea for this project.',
'Would you be able to read a one-page list of questions before we begin interviewing residents? I particularly need to know whether the wording is clear and whether any important topic is missing. The draft contains eight questions, so I hope the review would take only a short time. I can send it whenever you find convenient.',
'We hope to begin next month, but I can adjust the schedule around your availability. Any brief comments would help us prepare more carefully.'
],
cn=['我正在筹备社区历史学生项目，需要访谈设计建议。您的地方史研讨课启发了这个项目。','开始访谈居民前，能否请您审看一页问题清单？尤其希望了解措辞是否清楚、是否遗漏重要主题。草稿八个问题，审阅应只需较短时间。我可在您方便时发送。','我们希望下月开始，但能配合您的时间调整。简短意见也能帮助我们准备得更细致。'],
slots=[('the history of our neighbourhood','【项目主题】'),('interview design','【需要帮助的方面】'),('Your seminar on local history gave me the idea for this project','【联系背景：完整句】'),('read a one-page list of questions','【具体请求：动词原形短语】'),('interviewing residents','【下一步工作：doing短语】'),('whether the wording is clear and whether any important topic is missing','【反馈重点：whether从句】'),('eight questions','【材料规模】'),('next month','【计划时间】'),('prepare more carefully','【帮助带来的效果：动词原形短语】')],
notes=['请求帮助要说明审什么、审多少、何时要；给对方判断工作量的依据。','时间安排留余地，避免把求助写成对老师下命令。','如果题目要求附件，可提附件；本例没有声称已发送草稿。']),
dict(id='S11',title='申请岗位＋资格与职责对应',tag='apply／state qualifications',salutation='Dear Selection Committee,',closing='Yours sincerely,',signature='Li Ming',
prompt='自拟训练：申请校园开放日英文讲解志愿者，介绍相关经验及可承担的工作，约100词。',
body=[
'Please consider my application for the volunteer guide position at the campus open day. I am currently in my second year and can communicate comfortably with visitors in English.',
'Last term, I helped new students find classrooms and answered questions about library services. That experience taught me to give clear directions and listen patiently when someone was uncertain. For the open day, I could lead small groups around campus and explain how common facilities are used. I am available for the preparation meeting as well as the event itself.',
'I would welcome an interview or a short trial task if that helps your selection. My contact details are included in the application form.'
],
cn=['请考虑我申请校园开放日讲解志愿者。我是二年级学生，能用英语与访客顺畅交流。','上学期我帮助新生找教室并解答图书馆服务问题，学会了清楚指路、耐心听取疑问。开放日可带小组参观校园并介绍常用设施，也能参加准备会和正式活动。','如有助于选拔，我愿意面试或完成简短试做任务。申请表中有我的联系方式。'],
slots=[('volunteer guide position','【申请岗位】'),('the campus open day','【项目】'),('currently in my second year','【年级身份：副词＋介词短语】'),('communicate comfortably with visitors in English','【相关能力：动词原形短语】'),('I helped new students find classrooms and answered questions about library services','【真实或题设经验：完整从句】'),('give clear directions and listen patiently when someone was uncertain','【经验形成的能力：动词原形短语】'),('lead small groups around campus and explain how common facilities are used','【能承担的职责：动词原形短语】'),('the preparation meeting as well as the event itself','【可参加的环节】'),('an interview or a short trial task','【后续选拔形式】'),('the application form','【联系方式载体】')],
notes=['写与岗位相关的一项经验，解释它如何支持职责；不要只列性格形容词。','题干没给身份时可合理自拟；必须保持前后年级、时间、经历一致。','如题目要求随信附简历，用自己的内容调整结尾；不要声称不存在的附件。']),
dict(id='S12',title='辞职＋感谢＋交接',tag='resign／explain／arrange handover',salutation='Dear Ms Wilson,',closing='Yours sincerely,',signature='Li Ming',
prompt='自拟训练：因研究安排变化，辞去学生期刊助理工作，说明原因并安排交接，约100词。',
body=[
'I need to leave my assistant role at the student journal, with my final working day proposed as June 20. A change in my research schedule now requires me to spend weekdays at another campus.',
'Working with the editorial team has taught me how to check details and manage deadlines. I am grateful for the patient guidance I have received. Before leaving, I will finish the articles currently assigned to me and prepare a clear record of unfinished work. I can also explain the filing system to the next assistant.',
'Would this handover arrangement work for you? I want to make the change as easy as possible for the team.'
],
cn=['因研究安排变化，工作日需要前往另一校区，我需要离开学生期刊助理岗位，提议最后工作日为6月20日。','与编辑团队工作让我学会核对细节与管理截止日期，感谢耐心指导。离开前会完成已分配文章，整理未完成工作记录，并可向下一位助理说明归档系统。','请告知这一交接安排是否合适。我希望尽量减轻变动给团队带来的负担。'],
slots=[('my assistant role at the student journal','【辞去的岗位】'),('June 20','【拟最后工作日】'),('A change in my research schedule now requires me to spend weekdays at another campus','【原因：完整句】'),('the editorial team','【共事团队】'),('check details and manage deadlines','【收获：动词原形短语】'),('the articles currently assigned to me','【将完成的任务】'),('a clear record of unfinished work','【交接材料】'),('explain the filing system to the next assistant','【交接协助：动词原形短语】')],
notes=['说明离职日期与原因；若题干有明确日期，不能另改。','表达感谢不必写过度赞美，交接比长篇客套更重要。','final working day proposed as表示提出安排；若已确定，按实际语境改写。']),
dict(id='S13',title='祝贺＋后续准备建议',tag='congratulate／offer preparation advice',salutation='Dear Anna,',closing='Best wishes,',signature='Li Ming',
prompt='自拟训练：祝贺Anna获得交换学习机会，给她两项出发前的准备建议，约100词。',
body=[
'Congratulations on being selected for the exchange program! You worked hard for this opportunity, and I am excited to hear that you will be studying abroad next term.',
'Before you leave, it may help to read the host university’s course descriptions and list the subjects that interest you. This will make discussions with your adviser more productive. I would also suggest contacting the accommodation office early to ask what is provided in the rooms. Knowing this could save you from packing things that are already available there.',
'You have an exciting few months ahead. If you want someone to check your preparation list, I would enjoy going through it with you.'
],
cn=['祝贺你入选交换项目！你为此付出努力，很高兴得知下学期你将出国学习。','出发前可阅读对方学校的课程介绍，列出感兴趣的科目，便于与导师高效讨论。也建议及早问住宿办公室房间有哪些用品，以免带上当地已经提供的东西。','未来几个月令人期待。如需一起检查准备清单，我很乐意。'],
slots=[('being selected for the exchange program','【祝贺事项：doing短语】'),('you will be studying abroad next term','【好消息：完整从句】'),('read the host university’s course descriptions and list the subjects that interest you','【建议一：动词原形短语】'),('make discussions with your adviser more productive','【建议一的作用：动词原形短语】'),('contacting the accommodation office early to ask what is provided in the rooms','【建议二：doing短语】'),('save you from packing things that are already available there','【建议二的作用：动词原形短语】'),('your preparation list','【可协助的材料】')],
notes=['祝贺只需点明好消息，主体按题目要求安排准备建议。','Congratulations on后接名词或doing；不要接原形动词。','建议应与新阶段相关，不把留学准备写成通用人生大道理。']),
dict(id='S14',title='提出方案＋征求意见',tag='present a plan／ask for views',salutation='Dear Tom,',closing='Best wishes,',signature='Li Ming',
prompt='自拟训练：与Tom合作调查校园食物浪费，提出初步方案并征求意见，约100词。',
body=[
'For our survey of food waste on campus, I suggest starting with the main dining hall. It serves students from different departments, which could give us a useful range of responses.',
'We could observe the lunch period on two weekdays and use a brief questionnaire afterwards. The questions should cover portion sizes, food preferences and reasons for leaving food. I can prepare the draft questionnaire, while you could check whether the dining hall manager will allow the survey. We should avoid collecting names so that students can respond freely.',
'Does this approach seem manageable to you? Please suggest any changes, especially to the questions, before we settle the schedule together.'
],
cn=['关于校园食物浪费调查，我建议从主食堂开始。它服务不同院系学生，能带来较广泛的回答。','可观察两个工作日的午餐，再用简短问卷，涵盖分量、口味及剩饭原因。我起草问卷，你确认食堂经理是否允许。避免收集姓名，让学生自由回答。','这一做法对你来说可行吗？正式安排时间前，请提出修改意见，尤其是问题设计。'],
slots=[('food waste on campus','【调查主题】'),('the main dining hall','【调查地点】'),('It serves students from different departments, which could give us a useful range of responses','【选择理由：完整句】'),('observe the lunch period on two weekdays and use a brief questionnaire afterwards','【方法与时段：动词原形短语】'),('portion sizes, food preferences and reasons for leaving food','【调查内容】'),('prepare the draft questionnaire','【我方分工：动词原形短语】'),('check whether the dining hall manager will allow the survey','【对方分工：动词原形短语】'),('avoid collecting names so that students can respond freely','【注意事项：动词原形短语】'),('the questions','【重点征询方面】')],
notes=['方案至少有对象／地点、方法、分工；再用明确问句征求意见。','对合作者用could、suggest体现商议，别把未获同意的安排写成既定命令。','调查保护信息的细节用于本训练场景；换题后只保留相关内容。']),
dict(id='S15',title='招募通知：任务、条件与报名',tag='notice／recruit volunteers',format='notice',heading='Notice',signature='Campus Museum',date='May 6, 2027',
prompt='自拟训练：校园博物馆招募周末导览志愿者。写通知交代工作、要求与报名方式，约100词。',
body=[
'The Campus Museum needs student volunteers to guide visitors during its weekend history exhibition. The work involves welcoming small groups, explaining selected exhibits and helping visitors find the correct rooms.',
'Applicants should be comfortable speaking English and able to attend a training session on May 15. Previous guiding experience is useful but is not required, as basic information about the exhibits will be provided. Volunteers should be available for at least one morning or afternoon each weekend in June.',
'To apply, send a brief introduction and your available times to museum@example.org by May 10. Shortlisted students will receive details of a short conversation with the museum team.'
],
cn=['校园博物馆需要学生志愿者，为周末历史展览提供导览，包括接待小组、讲解部分展品和指引房间。','申请者应能自如使用英语，并能参加5月15日培训。有经验更好，但不强制，馆方将提供基本资料。6月每个周末至少可值班一个上午或下午。','5月10日前将简短自我介绍与空闲时间发至指定邮箱。入围者将收到与馆方简短交流的安排。'],
slots=[('The Campus Museum','【发布机构】'),('its weekend history exhibition','【活动】'),('welcoming small groups, explaining selected exhibits and helping visitors find the correct rooms','【工作职责：并列doing短语】'),('comfortable speaking English','【能力条件：形容词短语】'),('a training session on May 15','【培训安排】'),('Previous guiding experience','【相关经验】'),('basic information about the exhibits','【将提供的支持】'),('at least one morning or afternoon each weekend in June','【时间承诺】'),('a brief introduction and your available times','【申请材料】'),('museum@example.org','【报名渠道】'),('May 10','【截止日期】'),('a short conversation with the museum team','【选拔环节】')],
notes=['通知用标题、正文及发布者落款；不用Dear、Yours sincerely。','日期可按题目及所选格式处理；本例通知日期、报名、培训、上岗先后合理。','example.org为示例邮箱，考试中按题目替换；不得把发布日期当活动日期。']),
dict(id='S16',title='活动通知：事项、参与与提醒',tag='notice／announce an event',format='notice',heading='Notice',signature='Student Activities Office',date='March 2, 2027',
prompt='自拟训练：学生事务办公室发布校园旧物交换活动通知，说明安排、参加方式与注意事项，约100词。',
body=[
'A campus swap day will take place in the student centre on March 18, between 2 and 5 p.m. Students can bring books, stationery and other small items that are clean and usable.',
'Participants will display their items on shared tables and arrange exchanges directly with one another. No payment is involved. Please label each item clearly and arrive fifteen minutes early if you need space at a table. Electrical equipment will not be accepted because it cannot be checked at the venue.',
'Register at the activities office by March 12 if you wish to display items. Visitors who only want to browse may come without registering. Bring a reusable bag.'
],
cn=['校园旧物交换日将于3月18日下午2至5点在学生活动中心进行。学生可携带干净可用的书、文具等小物品。','参与者在共用桌上展示物品并自行交换，不涉及付款。请贴清标签，需要桌位者提前15分钟到场。现场无法检查电器，因此不接收电器。','希望展示物品者3月12日前到事务办公室登记。只参观者可直接前来。请带可重复使用的袋子。'],
slots=[('A campus swap day','【活动】'),('the student centre','【地点】'),('March 18','【活动日期】'),('2 and 5 p.m.','【开始时间】 and 【结束时间】'),('books, stationery and other small items that are clean and usable','【可带物品及要求】'),('display their items on shared tables and arrange exchanges directly with one another','【主要参与方式：动词原形短语】'),('No payment is involved','【规则一：完整句】'),('label each item clearly and arrive fifteen minutes early if you need space at a table','【准备提醒：动词原形短语】'),('Electrical equipment will not be accepted because it cannot be checked at the venue','【限制及理由：完整句】'),('the activities office','【登记地点／渠道】'),('March 12','【截止日期】'),('display items','【需登记的行为：动词原形短语】'),('Visitors who only want to browse may come without registering','【其他参与者安排：完整句】'),('a reusable bag','【所需物品】')],
notes=['题干若要求“给同学写email”，即使内容是活动告知也用书信格式；看指定文体。','活动通知要说明人如何参加，不能只有意义与口号。','多条规则要互相一致：本例只参观无需登记，摆摊需要登记。'])
]
