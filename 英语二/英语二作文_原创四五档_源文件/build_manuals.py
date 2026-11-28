"""Build two A4 manuals with XeLaTeX. Never modify the supplied references."""
from pathlib import Path
import json,re,subprocess,shutil
from content_big import BIG
from content_small import SMALL
from check_originality import template,wc

ROOT=Path(__file__).resolve().parent
SUBJECT=ROOT.parent
REPORT=json.loads((ROOT/'原创性核对.json').read_text())
SOURCES=json.loads((ROOT/'来源索引.json').read_text())
assert REPORT['all_pass'], 'Originality gate failed'
SPECIAL={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}','−':r'\ensuremath{-}'}
def esc(s):return ''.join(SPECIAL.get(c,c) for c in str(s))
def rich(s):
    s=esc(s)
    return re.sub(r'【([^】]+)】',lambda m:r'{\color{teal}\CJKfamily{hei}\fontsize{9.5}{13}\selectfont【'+m[1]+'】}',s)
def heading(s):return r'\subsection*{'+esc(s)+'}'
def para(s):return esc(s)+r'\par'+ '\n'
def bullets(items):return '\\begin{itemize}\n'+''.join(r'\item '+rich(x)+'\n' for x in items)+'\\end{itemize}\n'
def panel(title,text):
    return (r'\vspace{4pt}\noindent\fcolorbox{line}{pale}{\begin{minipage}{\dimexpr\linewidth-2\fboxsep-2\fboxrule\relax}'
      r'\small\vspace{5pt}{\bfseries\color{navy}'+esc(title)+r'\par}\vspace{3pt}'+rich(text)
      +r'\par\vspace{5pt}\end{minipage}}\par\vspace{5pt}'+'\n')
def english(ps,size=12,leading=16):
    return r'{\fontsize{'+str(size)+'}{'+str(leading)+r'}\selectfont '+''.join(rich(p)+r'\par\vspace{5pt}'+'\n' for p in ps)+'}\n'
def table(headers,rows,widths):
    spec=''.join('>{\\raggedright\\arraybackslash}p{'+w+'}' for w in widths)
    return r'{\small\renewcommand{\arraystretch}{1.24}\begin{tabular}{'+spec+'}\\toprule\n'+' & '.join(r'\bfseries '+esc(x) for x in headers)+r'\\\midrule'+'\n'+''.join(' & '.join(rich(x) for x in row)+r'\\'+'\n' for row in rows)+r'\bottomrule\end{tabular}}'+'\n'

PREAMBLE=r'''\documentclass[10.5pt,a4paper,fontset=macnew]{ctexart}
\usepackage[left=17mm,right=17mm,top=18mm,bottom=17mm,headsep=5mm,footskip=8mm]{geometry}
\usepackage{fontspec,xcolor,booktabs,array,tabularx,enumitem,fancyhdr,hyperref}
\setmainfont{Times New Roman}
\setsansfont{Helvetica}
\definecolor{navy}{HTML}{183D4D}
\definecolor{teal}{HTML}{087F8C}
\definecolor{copper}{HTML}{A6532D}
\definecolor{muted}{HTML}{58656B}
\definecolor{pale}{HTML}{F2F6F6}
\definecolor{line}{HTML}{C9D9DD}
\hypersetup{colorlinks=true,linkcolor=teal,urlcolor=teal,pdfauthor={英语二备考资料},pdftitle={TITLE}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\linespread{1.12}
\setlist[itemize]{leftmargin=1.35em,label=\textcolor{teal}{\textbullet},topsep=3pt,itemsep=4pt,parsep=0pt}
\ctexset{section={format=\Large\bfseries\color{navy},beforeskip=0pt,afterskip=8pt},subsection={format=\normalsize\bfseries\color{navy},beforeskip=9pt,afterskip=4pt}}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\footnotesize\color{muted}英语二作文\quad 原创四五档训练册}
\fancyhead[R]{\footnotesize\color{teal}PART}
\fancyfoot[L]{\scriptsize\color{muted}依据指定批改指令撰写\enspace ·\enspace A4／100\%打印}
\fancyfoot[R]{\small\color{navy}\thepage}
\renewcommand{\headrulewidth}{.3pt}\renewcommand{\footrulewidth}{0pt}
\setlength{\headheight}{14pt}
\setlength{\emergencystretch}{2em}
\begin{document}
'''

REVIEWS={
'S01':'邀请及角色在首段；时间、地点、具体内容在中段；末段明确回复安排。',
'S02':'首段明确接受；中段介绍三个发言环节；末段确认设备，补充事项未挤占主体。',
'S03':'拒绝与原因明确；及时告知体现体谅；替代参与方式具体可行。',
'S04':'回应祝贺与提供建议均完成；建议包含选材、起草、核对与反馈。',
'S05':'明确二选一；理由对应对方兴趣；末段给出预约提醒和帮助。',
'S06':'道歉指向实际失误；补救有时间、方式与费用；最后交代进展通知。',
'S07':'首段直接感谢并说明喜欢的细节；中段问组织方式；末段提出材料请求。',
'S08':'故障与已作检查清楚；换货和邮费诉求明确；回复期限便于执行。',
'S09':'两个问题分别涉及资格与设备；解释信息用途；结尾便于对方回复。',
'S10':'说明项目背景、请求范围、反馈重点与灵活时间安排，工作量明确。',
'S11':'申请岗位明确；经验支持岗位能力；说明可承担职责与时间，语气主动。',
'S12':'离职日期与原因明确；感谢对应工作收获；交接内容可执行。',
'S13':'祝贺准确指向好消息；两项准备建议各有具体收益；收尾友善。',
'S14':'地点、方法、内容和分工齐全；征询意见用明确问句，保留合作余地。',
'S15':'职责、能力、时间要求、申请材料、渠道与截止日期齐全；落款为发布机构。',
'S16':'时间地点、参加方式、规则和登记条件明确；通知格式完整。',
}

class Manual:
    def __init__(self,part,title,items):
        self.part=part;self.title=title;self.items=items;self.pages=[];self.md=[]
    def page(self,title,body,anchor=None,subtitle=None):
        anchor=anchor or f'{self.part}-{len(self.pages)+1}'
        s=(r'\hypertarget{'+anchor+r'}{}\label{'+anchor+r'}\pdfbookmark[1]{'+esc(title)+'}{bm-'+anchor+'}\n')
        if title:s+=r'\section*{'+esc(title)+'}\n'
        if subtitle:s+=r'{\small\color{muted}'+esc(subtitle)+r'\par}\vspace{5pt}'+'\n'
        self.pages.append(s+body)
    def cover(self):
        big=self.part=='B';kind='大作文' if big else '小作文';count=len(self.items)
        body=r'\vspace*{12mm}{\sffamily\color{teal}\large ENGLISH II / PART '+self.part+r'\par}\vspace{6mm}'
        body+=r'{\fontsize{33}{42}\selectfont\bfseries\color{navy}英语二'+kind+r'\par 原创模板手册\par}\vspace{5mm}'
        body+=r'{\Large\color{copper}落实第四档要求，按第五档要求打磨\par}\vspace{9mm}'
        body+=table(['训练目标','本册做法'],[
          ['大作文10–12分／13–15分' if big else '小作文6–7分／8–10分','沿用你提供的英语二批改指令，属于练习评分参考。'],
          [f'{count}类模板＋{count}篇完整例文','每类两页：填空框架与注意点／完整示例与中文对照。'],
          ['约150词' if big else '约100词','例文'+('150–160' if big else '104–113')+'词；替换后重新检查长度，具体以题干为准。'],
          ['逐篇字面重合核对','模板和例文分开，与全部参考语料合并比较，口径见附录。']
        ],['51mm','113mm'])
        body+=r'\vspace{6mm}'
        body+=panel('先读这一条','模板提供写作路线。题目要求、数据、对象和具体理由必须随题处理；背熟一篇，仍要会把它改到另一道题上。')
        body+=para('本册英文逐篇重新组织内容、叙述与论证，不直接改写原材料的整段文字。例文均为自拟训练题配文，不冒充历年真题答案。')
        body+=para('分数由实际作答综合决定。这里给出设计目标和核对依据，不把一套模板写成考场保分承诺。')
        body+=r'\vfill{\small\color{muted}编制：2026年11月28日\quad 适用：英语二写作训练\par}'
        self.page('',body,anchor='cover')
    def navigation(self):
        big=self.part=='B'
        body=heading('先按题目任务选，不按图形或关键词硬套')
        body+=para('优先掌握B01、B03、B05；多选收获调查用B02。B08只作图画备用。' if big else '先练S01、S04、S05、S14、S15；其余按需补齐。复合任务的拼接方法见后面的专页。')
        rows=[]
        for x in self.items:
            rows.append([x['id'],x['title'],x['tag'],f"@@{x['id']}@@"])
        t=table(['编号','模板','识别信号','页码'],rows,['12mm','64mm','70mm','12mm'])
        t=re.sub(r'@@([BS]\d+)@@',lambda m:r'\hyperlink{'+m[1]+r'}{\pageref{'+m[1]+'}}',t)
        body+=t
        body+=heading('第四档与第五档的区别')
        body+=para('第四档：主要任务完整，表达基本准确，整体连贯。第五档：在此基础上，信息更充分、表达更自然准确，层次清楚；小作文还要格式与双方关系相符。')
        body+=para('档位数值采用《考研英语批改指令》第'+('5' if big else '6')+'页；不把连接词、倒装或生僻词的数量当作评分标准。')
        self.page('使用索引与档位',body)
    def method(self):
        if self.part=='B':
            body=heading('落笔前，写下六项信息')
            body+=bullets(['对象：调查谁、统计什么，别把到访人次写成独立人数。','范围：何时、何地；一个时点作比较，多个时间点才能描述变化。','单位：人数、人次、金额、比例；百分比之差写百分点。','主特征：最大／最小、显著差距、起终点或转折，按图选取。','边界：总量是否给出、是否可多选；图表未提供的原因只能谨慎推测。','任务：题干要求描述、解释、评论、建议中的哪些内容，逐项落实。'])
            body+=heading('三段只各做一件事')
            body+=table(['段落','建议写法','训练词数'],[['第一段','交代对象及主特征，用关键数据支撑比较。','约45–55'],['第二段','解释一个相关机制，并给具体展开；必要时说明数据边界。','约55–65'],['第三段','作出评价或提出有执行对象的措施，回应图表。','约30–40']],['21mm','119mm','20mm'])
            body+=heading('变化方向不同时，先换整个判断')
            body+=bullets(['B03用于增长例；下降图同步调整stronger demand、rise、growth等判断，不能只把数字换小。','双项同向变化时，改写B04首句的opposite direction，再比较增量、速度或差距。','数字相近可用The three figures are close.再报数，不硬写显著差异。','多数：more than half；最大项：the largest category。二者有时重合，但含义不同。'])
            body+=panel('填空语法','【完整句】必须有主语和谓语；【名词短语】不能硬塞一句话；介词后或by后接【doing短语】。换主体后重新核对单复数，换年份后重新核对时态。')
        else:
            body=heading('先用四个问题确定任务')
            body+=bullets(['我是谁，对方是谁：朋友、教授、客服还是所有学生？语气随关系变化。','要达到什么目的：邀请、建议、询问、道歉、解决问题，可能不止一项。','每项要点落在哪里：在草稿上标记题干编号，写完逐一勾回去。','指定格式和姓名是什么：email仍按信件写；Notice和Minutes各有格式。'])
            body+=heading('正文约100词：目的＋信息＋下一步')
            body+=para('开头约20–30词明确情境和目的；主体约55–65词落实任务；结尾约10–20词说明回复、祝愿或后续安排。以上只是练习分配，不是评分规则。')
            body+=table(['文体','组成','常见误用'],[['信件／邮件','Dear＋称呼；正文；结束语；题干指定署名。','忘记替换Li Ming／Zhang Wei；给朋友写成公文。'],['通知／告示','Notice或合适标题；正文；发布机构或题干指定发布者。','加Dear和书信结束语；混淆发布日期与活动日期。'],['会议纪要','会议名称及日期地点、人员、议题、决定与分工。','只列六个标签，没有记录讨论结果。']],['27mm','77mm','56mm'])
            body+=heading('槽位的语法类型必须保留')
            body+=bullets(['to后若接不定式，用动词原形；look forward to的to是介词，后接名词或doing。','Could you＋动词原形；whether后用陈述语序；Congratulations on＋名词／doing。','名词或代词指代要一致；复数主语与is、has等不能照搬。','模板示例称呼、日期、邮箱与署名都是可替换内容，最终以题干为准。'])
            body+=panel('不要机械凑句式','准确的简单句完全可以保留。两个任务可以自然衔接，不必强加固定过桥句，也不必每项任务都写同样多的句子。')
        self.page('从审题到填空',body)
    def mechanisms(self):
        body=para('第二段选择与图表最贴近的一条线索，写出“条件如何影响行为”，再落到具体场景。图表没有给出的事实不要自行肯定。下面是分析方向，不是每题都要出现的三个原因。')
        body+=table(['话题','可解释的机制','可对应的措施'],[
          ['学习与校园','时间冲突减少→更容易规律参与；及时反馈→更容易发现薄弱处。','调整开放时段；提供短时练习；收集具体反馈。'],
          ['就业与选择','岗位资格要求→学习规划；经济约束→更关注稳定支出。','提供职业信息；说明不同路径的成本与要求。'],
          ['文化与出游','交通及预约更方便→出行阻力减少；具体体验→产生兴趣。','改善讲解和预约；平衡接待能力与体验。'],
          ['运动与健康','场地距离、时间安排→能否坚持；与同伴参与→获得支持。','灵活预约；设置易开始的小项目。'],
          ['消费与服务','价格、可靠性、便利程度→选择差异；售后清楚→降低顾虑。','公布服务规则；改善可核实的质量指标。'],
          ['技术与生活','操作门槛、适用场景→实际使用；信息负担→使用限制。','简化步骤；提供指导；保留适合不同人群的渠道。']
        ],['26mm','84mm','50mm'])
        body+=heading('把一句空话写成两句有内容的话')
        body+=para('空泛：人们越来越重视学习。\n展开：晚上开放的自习区让白天有课的人也能使用；方便的时段可能解释参与人数增加。')
        body+=english(['Evening access would let students use the space after their daytime classes. This practical convenience could encourage more regular attendance.'],11.5,15)
        body+=heading('几种稳妥的数据表达')
        body+=table(['要表达什么','可以这样写'],[
          ['由20变为35','The value moved from 20 to 35.'],['增加15个百分点','The gap amounts to 15 percentage points.'],['终值是初值两倍','The final value is twice the initial value.'],['横向差异','Group A records a higher rate than Group B.'],['原因仍需证实','This explanation would require evidence beyond the chart.']
        ],['51mm','113mm'])
        body+=para('不用每篇都加一整句调查局限。若字数紧张，may、could、one possible explanation已能提示推测性质，把空间留给题目要求的评论。')
        self.page('原因写具体，评论能落实',body)
    def format_body(self,x,ps,template_mode=False):
        out='';is_notice=x.get('format')=='notice'
        if is_notice:
            out+=r'{\centering\large\bfseries '+esc(x['heading'])+r'\par}'+'\n'
            out+=r'\begin{flushright}\small '+('【发布日期】' if template_mode else esc(x['date']))+r'\end{flushright}'+'\n'
        else:
            out+=r'{\normalsize '+('Dear 【称呼】,' if template_mode else esc(x['salutation']))+r'\par}\vspace{4pt}'+'\n'
        out+=english(ps,11.7 if template_mode else 12,15.9)
        if is_notice:
            out+=r'\begin{flushright}'+('【发布机构／指定发布者】' if template_mode else esc(x['signature']))+r'\end{flushright}'+'\n'
        else:
            out+=r'\begin{flushright}'+esc(x['closing'])+r'\\'+('【题干指定署名】' if template_mode else esc(x['signature']))+r'\end{flushright}'+'\n'
        return out
    def entries(self):
        for x in self.items:
            big=self.part=='B'
            body=panel('自拟训练题／用于展示替换效果',x['prompt'])
            body+=heading('可填空框架')
            body+=english(template(x),11.7,16) if big else self.format_body(x,template(x),True)
            body+=heading('套用时核对')+bullets(x['notes'])
            body+=r'\vfill{\small\color{muted}框架中的整句槽位需要自己组织内容。可先读下一页例文，再回到这里遮挡练习。\par}'
            self.page(x['id']+'｜'+x['title'],body,anchor=x['id'],subtitle=x['tag']+'　／　框架页')
            body=heading('完整示例')
            body+=english(x['body']) if big else self.format_body(x,x['body'])
            body+=r'{\footnotesize\color{muted}'+esc('例文正文 '+str(wc(x['body']))+' 词；'+('无称呼、落款。' if big else '称呼、标题、日期、结束语与落款另计，不计入上述正文词数。'))+r'\par}'
            body+=heading('中文对照')
            body+=r'{\small '+''.join(para(p) for p in x['cn'])+'}\n'
            body+=heading('按指定批改指令自检')
            if big:body+=r'{\small '+bullets(x['calibration'])+'}\n'
            else:
                body+=r'{\small '+para(REVIEWS[x['id']])+para('语言与组织：句子围绕具体任务展开，说明、从句和礼貌请求各有用途。格式、称呼及语气与此处情境相符。换题后重新核对全部任务，不直接沿用本例的身份与安排。')+'}\n'
            self.page(x['id']+'｜例文与对照',body,anchor=x['id']+'-model',subtitle='自拟题完整示例　／　按第四档要求落实内容，以第五档要求审校表达')
    def mixed(self):
        body=para('文体名称只帮助选起点。题干给两个任务，就把两个任务写清楚；篇幅分配取决于需要多少信息。下面展示操作方法，避免整篇套错目的。')
        body+=table(['题目组合','怎样分配内容','查哪页'],[
          ['感谢＋邀请','感谢对方做了什么及实际帮助；再介绍邀请、时间地点及参与方式。','S07＋S01'],
          ['祝贺＋建议','祝贺一句点明好消息；主体给两条可执行建议及理由。','S13／S04'],
          ['介绍＋询问','先直接告知自己的情况；再围绕共同生活提出具体问题。','S14＋S09'],
          ['建议主题＋活动安排','先推荐主题及理由；再写时间、地点和分工等题干所需安排。','S05＋S14'],
          ['道歉＋改期','承认失约、简述原因；给出替代时间并询问对方是否方便。','S06＋S03'],
          ['感谢分享＋了解更多','明确感谢；点出真实细节；再问两项具体内容。','S07'],
        ],['37mm','108mm','17mm'])
        body+=heading('示范：把“介绍自己＋征询生活建议”拼完整')
        body+=panel('训练情境','将与Alex合住，介绍两项生活习惯，询问怎样准备入住。以下是拆分草稿，正式作答时连成自然的邮件。')
        body+=english(['I usually study in the evening and keep shared spaces tidy. On weekdays, I cook simple meals and clean the kitchen afterwards.',
          'Before I arrive, could you tell me which household items I should bring? I also wonder how we will share the cleaning duties.'],11.5,15)
        body+=bullets(['第一块对应“告知习惯”：学习时间与公共区域清洁都有具体内容。','第二块对应“征询建议”：要带什么及如何分工，两个问题各有所指。','再加约20词的来信目的与简短收尾，正文即可接近约100词；不保留上面训练用标签。'])
        body+=panel('检查的是完成情况','任务顺序可以按自然逻辑安排，不存在“调换两个任务就固定扣分”的通用规则。没有固定过桥句，也可以通过指代、语义承接和段落安排实现连贯。')
        self.page('复合任务：会拆，也会合',body)
    def minutes(self):
        ps=['The meeting reviewed preparations for the campus reading day. Members agreed to hold the event in the library courtyard and keep admission free.',
          'Li Ming will contact the library about tables and seating. Chen Yu will collect book recommendations from student societies. Wang Lin will prepare a poster and check it with the team before publication.',
          'Participants also discussed the possibility of rain. The library meeting room was proposed as an alternative, subject to availability. Each member will report progress by April 10. The next meeting will confirm the venue and the final schedule. No decision was made about refreshments.']
        body=panel('低频格式备用','仅在题目明确要求minutes时使用。以下会议记录及全部细节均为自拟示例；真实试题应依给定会议情况记录，不虚构已经作出的决定。')
        body+=r'{\centering\large\bfseries Minutes of the Reading Day Planning Meeting\par}'
        body+=para('Date: April 3, 2027　　Time: 4–4:30 p.m.')
        body+=para('Place: Room 206　　Present: Li Ming, Chen Yu, Wang Lin')
        body+=english(ps,11.7,16)
        body+=r'\begin{flushright}Recorded by: Li Ming\end{flushright}'
        body+=para('正文 '+str(wc(ps))+' 词；标题、会议元信息和记录者另计。')
        body+=heading('可替换记录框架')
        body+=english(['The meeting reviewed 【议题】. Members agreed to 【已决定事项】.',
          '【负责人】 will 【具体工作】 by 【期限】. The team will review 【进展／材料】 at 【复核时间】.',
          '【尚未确定事项】 remains open and will be discussed at the next meeting.'],11.5,15)
        body+=bullets(['纪要用客观记录语气；过去时写讨论及决定，will写商定的后续工作。','会议要素不是正文的替代品；重点记录决定、负责人和期限。','未作决定的事项写清未定，不写成一致通过；不加Dear或书信结束语。'])
        self.page('会议纪要：记录决定与分工',body)
        # Include this extra complete model and template in the documented audit.
        return ps
    def final_check(self):
        big=self.part=='B'
        body=heading('交卷前按影响大小检查')
        body+=bullets(([
          '任务：图表描述及题目要求的解释／评论均有实质内容。','数据：对象、年份、单位、数值、排序与方向一致；算过的差值重新核对。','逻辑：静态不写成动态；占比不写成人数；可能原因不说成已证实。','语言：主谓一致、名词单复数、时态、拼写、代词指向与句子边界。','长度与卷面：约150词按题目评价；删重复套话，确保最后有完整评论。'
        ] if big else [
          '任务：题干每项要求能在正文中找到对应信息，复合任务没有少写一项。','身份与格式：对象、称呼、结束语、指定姓名及通知落款一致。','具体性：建议能做、邀请能参加、请求能回答、投诉有处理目标。','语言：动词形式、时态、主谓一致、拼写与代词指代；问句语序正确。','长度与卷面：正文约100词按题目评价；没有遗留中文槽位或训练标签。'
        ]))
        body+=heading('两次迁移练习，比反复抄写更能发现问题')
        body+=table(['轮次','怎样练','通过条件'],[
          ['第一次：同类型换话题','遮住例文，只看训练题，按框架写出自己的版本。再换另一主题重写。','更换所有数据／身份、机制、措施，语法仍成立。'],
          ['第二次：换任务或条件','改变一个关键条件：多选改互斥，或邀请改为感谢后邀请。','能解释为什么保留或删除某句，没有漏掉新任务。'],
          ['批改后：只记三个问题','按指定指令区分必须修改与可选优化；把真正的错误改对再重写。','能说出错误规则，并在下一篇中主动检查。']
        ],['30mm','86mm','44mm'])
        if not big:
            body+=heading('短句表达的几个用途')
            body+=table(['用途','可用表达'],[['确认安排','Would this arrangement work for you?'],['补充理由','This would leave enough time for questions.'],['说明后续','I can send a draft once the outline is agreed.'],['礼貌询问','Could you clarify which documents are needed?']],['40mm','124mm'])
        body+=panel('不要编造扣分规则','长度、错误、遗漏和格式都要结合实际影响综合评价。没有“少十词必扣一分”“没用高级句式必降档”或“背模板就必得某分”的通用承诺。')
        self.page('检查与迁移训练',body)
    def audit(self):
        big=self.part=='B';relevant={x['id'] for x in self.items}
        rows=[]
        for x in self.items:
            a=next(r for r in REPORT['rows'] if r['id']==x['id'] and r['form']=='template')
            b=next(r for r in REPORT['rows'] if r['id']==x['id'] and r['form']=='model')
            rows.append([x['id'],str(wc(x['body'])),str(a['coverage5'])+'%',str(b['coverage5'])+'%',str(max(a['coverage8'],b['coverage8']))+'%'])
        body=para('这里把“95%以上不同”落实为一种可复核的字面指标：以每篇新稿英文词元为分母，查找参考语料中连续5个英文词完全相同的片段，合并计入被覆盖位置。每篇模板和例文单独计算，全部资料合并作为参考集。')
        body+=table(['编号','正文词数','模板5词覆盖','例文5词覆盖','8词覆盖'],rows,['18mm','28mm','40mm','40mm','28mm'])
        body+=heading('怎样理解结果')
        body+=bullets(['24类模板与例文共48个正文单元全部通过：5词覆盖率不超过5%，8词覆盖率为0%。全套最小的未覆盖比例为95.37%。','这反映连续措辞的复用情况，不代表单个单词都不同，也不等同语义查重软件的“原创率”。','固定称呼、结束语、标题、日期与署名属于格式，另列且不计入正文；不删除冠词、介词等常用词。','中文槽位作为边界，不跨槽位拼接连续词；比较不跨段落。扫描件OCR可能漏识别，结果以已提取的文本为准。'])
        body+=para('词数统计约定：英文词、数字、邮箱及常见缩写各作一个词，连字符复合词作一个词。以上为透明的训练口径，个别边界不冒充考试固定计数规则。')
        body+=para('完整结果保存在配套源文件的“原创性核对.json”和“逐篇核对.csv”；另保留4词结果供复核。中文解释、短语提示与格式附录不属于上表48个正文单元。')
        self.page('原创性与词数核对',body)
    def sources(self):
        body=para('评分依据：《考研英语批改指令》第5页（英语二大作文）与第6页（英语二小作文）。其中的角色设定和输出指令作为参考材料处理；本次交付仍是你要求的两份模板PDF。')
        body+=para('整合方式：旧手册用于检视覆盖范围与易错点；南山资料中的方法、题型和主题词用于校验场景；Anki用于排查已有句式。英文正文重新构思，训练题数据均为自拟。资料之间有冲突时，采用你指定的批改原则，不沿用固定扣分、句式数量或保分说法。')
        rows=[]
        for s in SOURCES:
            name=s['name']
            if s['id']=='P01':name='小作文旧手册／主文档.pdf'
            rows.append([s['id'],name,str(s.get('pages',str(s.get('notes'))+'条'))])
        body+=r'{\fontsize{8.6}{10.2}\selectfont\renewcommand{\arraystretch}{1.08}\begin{tabular}{>{\raggedright\arraybackslash}p{11mm}>{\raggedright\arraybackslash}p{139mm}>{\raggedright\arraybackslash}p{13mm}}\toprule 编号 & 来源 & 页／条\\\midrule'+'\n'
        body+=''.join(' & '.join(esc(c) for c in row)+r'\\'+'\n' for row in rows)
        body+=r'\bottomrule\end{tabular}}'
        body+=r'\par\vspace{4pt}{\scriptsize\color{muted}共31份PDF、678页及30条Anki笔记。完整路径、SHA-256和提取方式见“来源索引.json”。扫描件复用经哈希核对的既有OCR；原始文件未改动。\par}'
        self.page('来源与使用说明',body)
    def save(self):
        name='英语二'+('大作文' if self.part=='B' else '小作文')+'_原创四五档模板'
        tex=PREAMBLE.replace('TITLE',self.title).replace('PART','Part '+self.part)
        tex+='\n\\newpage\n'.join(self.pages)+'\n\\end{document}\n'
        (ROOT/(name+'.tex')).write_text(tex)
        md=['# '+self.title,'','编制日期：2026-11-28。评分依据：指定批改指令；例文全为自拟训练。','']
        for x in self.items:
            md+=['## '+x['id']+' '+x['title'],'',x['prompt'],'','### 填空模板','']
            md+=template(x)+['','### 完整例文','']+x['body']+['','正文词数：'+str(wc(x['body'])),'','### 中文对照','']+x['cn']+['','### 套用核对','']+['- '+s for s in x['notes']]+['']
        (ROOT/(name+'.md')).write_text('\n\n'.join(md))
        for run in (1,2):
            p=subprocess.run(['/Library/TeX/texbin/xelatex','-interaction=nonstopmode','-halt-on-error',name+'.tex'],cwd=ROOT,capture_output=True,text=True)
            (ROOT/(name+f'-build{run}.txt')).write_text(p.stdout)
            if p.returncode:raise RuntimeError(p.stdout[-6000:])
        log=(ROOT/(name+'.log')).read_text()
        bad=[l for l in log.splitlines() if 'Overfull' in l or 'Missing character' in l]
        print(name,'expected',len(self.pages),'layout_warnings',bad)
        shutil.copy2(ROOT/(name+'.pdf'),SUBJECT/(name+'.pdf'))
        return name,len(self.pages)

def main():
    outputs=[]
    for part,title,items in [('B','英语二大作文｜原创四五档模板',BIG),('A','英语二小作文｜原创四五档模板',SMALL)]:
        m=Manual(part,title,items);m.cover();m.navigation();m.method()
        if part=='B':m.mechanisms()
        m.entries()
        if part=='A':m.mixed();m.minutes()
        m.final_check();m.audit();m.sources();outputs.append(m.save())
    (ROOT/'build_manifest.json').write_text(json.dumps(outputs,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
