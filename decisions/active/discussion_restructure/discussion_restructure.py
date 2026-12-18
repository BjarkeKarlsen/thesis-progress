import re
T="/home/bjarkek/Documents/thesis/thesis/Chapters/"
raw=open(T+"5.Discussion.tex",encoding="utf-8").read().split("\n")
assert len(raw)==411 and raw[409]=="\\end{document}", len(raw)
def L(a,b): return "\n".join(raw[a-1:b])
def brk(t,phrase):
    assert t.count(phrase)==1,(t.count(phrase),phrase[:50]); return t.replace(phrase,"\n\n"+phrase)
def sub(t,o,n):
    assert t.count(o)==1,(t.count(o),o[:60]); return t.replace(o,n)
def tag(s): return "% [A268] "+s+"\n"

out=L(1,5)+"\n\n"+L(7,8)+"\n"
out+=tag("the Discussion is restructured as a draft. Sections: why the learned controllers fall behind, demand storage and closing the loop, scale and messages, why decision time grows, limitations (the three old limitation sections as one), the relation to earlier work moved to Related Work. The hypotheses framing is cut (author). Wording is kept except where a comment says so")
out+="\nThis chapter says what the findings mean and how far they reach. It explains why the learned controllers fall behind and why demand storage helps, what scale and messages show and why decision time grows, and then it sets out what limits the results.\n"

# ---------- 1 why the learned controllers fall behind
fb=L(79,97)
fb=sub(fb,"\\paragraph{Why the learned controllers fall behind.} The learned","\\paragraph{Locks and long waits.} The learned")
fb=brk(fb,"What sets the decentralised")
fb=sub(fb,"\n\nWhat sets the decentralised","\n\n\\paragraph{Waits of one agent.} What sets the decentralised")
import re as _re
_m=_re.search(r"The first[^\n]*\npolicies also trained",fb)
assert _m
fb=fb[:_m.start()]+"\n\n\\paragraph{Training length.} "+fb[_m.start():]
sec1="\n\\section{Why the learned controllers fall behind}\n"+tag("the paragraph of the same name was one of 241 words with three ideas, it is now three paragraphs")+fb+"\n\n"+L(99,108)+"\n\n"
sec1+="\\paragraph{The controllers.} The centralised controller sees where every agent is going and can keep agents out of each other's way. The agents it decides for also share one reward, so each decision is judged by an average, and that makes learning noisier. The two effects pull in opposite directions.\n"+tag("the reasons for the two controllers are from the hypotheses of the setup, which are cut")+"\n"+L(110,113)+"\n\n"
sec1+="\\paragraph{Changes that could bring them closer.} Three changes could bring the learned controllers closer to Token Passing.\n"+tag("was the section What could have been done differently, its bullets are paragraphs now")
sec1+="\n\\paragraph{Starting from Token Passing.} Training the policies first to\ncopy Token Passing's moves, as PRIMAL does with a planner\n\\citep{sartoretti2019primal}, would start them from a fleet that\nalready keeps up.\n\n"
sec1+="\\paragraph{Priority for put-aways.} A put-away waits in the same queue\nas the picks, oldest first. While it waits its units cannot be picked,\nso lines that need them wait too. At the load this costs little,\nbut a fleet that falls behind delays its put-aways most, just when the\nshelves run short. Handing out put-aways first would test whether that\nadds to the gap.\n\n"
sec1+="\\paragraph{A critic over the whole warehouse.} It was not used\n(Section~\\ref{sec:method:training}). It would not teach the decentralised\nagent the delay it causes others, because that follows from its own\nreward as its credit, not from what its critic sees.\n\n"
sec1+="\\paragraph{Longer test runs.} Longer test runs would not have helped. A learned run that falls behind\nfalls further behind the longer it runs, so a longer test would only lower\nits served share.\n"

# ---------- 2 demand storage and closing the loop
sec2="\n\\section{Demand storage and closing the loop}\n"
sec2+="\\paragraph{Why demand storage helps.} "+L(41,43).split("\\paragraph{Why adaptation helps.} ",1)[1]+"\n\n"
cl=L(139,148)
cl=sub(cl,"\\paragraph{The congestion-aware rule.} The intuition","\\paragraph{Closing the loop for Token Passing.} The intuition")
cl=sub(cl,"Token Passing's agents rarely do.","Token Passing's agents rarely do. Token Passing plans each path ahead, and an agent waits its turn as part of the plan.\n% [A264] [A268] the sentence on planning ahead explains the same result")
sec2+=cl+"\n\n"+L(150,157)+"\n\n"+L(159,164)+"\n\n"+L(166,174)+"\n\n"+L(176,180)+"\n"

# ---------- 3 scale and messages
sec3="\n\\section{Scale and messages}\n"+tag("new section, the Results answers RQ3 and RQ4 and the chapter had no place that explains them. Every sentence is from a paragraph or list item elsewhere in the old chapter, the pieces are listed in MOVES_A268.md")
sec3+="\\paragraph{Scale.} The policies were trained at 16 agents only. A policy trained at 32\nor 64 agents might keep up there, so the test of scale says how far a\npolicy carries over, not how well a controller can do at that size.\n\n"
sec3+="The decentralised controller reads a\nwindow of the same size at every fleet size, so its input looks the same in a\nlarger warehouse. Even so it serves less than the centralised controller at 32 and 64 agents (Chapter~\\ref{sec:exp:results}).\n\n"
sec3+="The distance label is divided by one fixed number, 50\n(Section~\\ref{sec:method:features}). In the 64-agent warehouse a trip\nreaches about 86 steps, so the label can pass 1 and is no longer near\nthe range of the other facts the network reads.\n\n"
sec3+="\\paragraph{Messages.} A network that is too simple may be why messages help only a little. Under congestion-aware storage the policy with messages serves no more than the one without, and the message part may be too small a part of the network to learn from. This is a possible reason and has not been tested.\n"

# ---------- 4 decision time
dt=L(46,76)
dt=sub(dt,"\\paragraph{Why decision time grows with the fleet.} The times are in","The times are in")
sec4="\n\\section{Why decision time grows with the fleet}\n"+dt+"\n"

# ---------- 5 limitations
sec5="\n\\section{Limitations}\n"+tag("the three old sections What the model leaves out, Choices that shape the results and Threats to validity are one section in three parts. A limit that was said in more than one of them is said once, the merges are listed in MOVES_A268.md")
sec5+="Some limits come from the model, some from the method and the training, and some from what the experiments cover.\n"
# 5.1 model
sec5+="\n\\subsection{The model}\n\\label{sec:disc:model}\n"+L(185,186)+"\n\n"+L(188,195)+"\n\n"+L(197,201)+"\n\n"
sec5+="\\paragraph{Stored stock never moves.} Stock that is on a shelf stays there until\nit is picked. A SKU that turns cold keeps its shelf near the workstations until it is picked\nempty, so demand storage gains less than a rule that also moves stock\nwould.\n"+tag("merged from the paragraph of the same name and the Threats item Stored stock never moves")+"\n"
sec5+=L(207,210)+"\n\n"+L(212,216)+"\n\n"
sec5+="\\paragraph{Locks at a workstation.} Agents can lock at a workstation on an aisle one lane wide\n(Section~\\ref{sec:pf:scope}). A category with all its\nworkstations on such aisles occurs in 14\\,\\% of the warehouses at 8\nagents and 27\\,\\% at 32 agents, and in 5 of the 20 test warehouses at\n8 agents. Locks are rare, and under congestion-aware storage up to 32\nagents those of the section-based and decentralised controllers sit on\nsuch warehouses. Locked seeds serve no less than the rest, so the layout\nexplains little of the gap to Token Passing.\n"+tag("was a Threats item")
# 5.2 method and training
sec5+="\n\\subsection{The method and the training}\n\\label{sec:disc:design}\n"+L(221,221)+"\n\n"+L(223,228)+"\n\n"+L(230,230)+"\n\n"+L(232,232)+"\n\n"
asg=L(234,241)
asg=sub(asg,"(Section~\\ref{sec:disc:related})","(Section~\\ref{sec:rw:compare})")
sec5+=asg+"\n\n"+L(243,246)+"\n\n"+L(256,265)+"\n\n"+L(267,268)+"\n\n"+L(270,273)+"\n\n"
net=L(275,280)+"\ntest it."
sec5+=net+"\n"+tag("the sentences on messages moved up to Scale and messages")+"\n"
sec5+=L(283,289)+"\n\n"
sec5+="\\paragraph{One training run per rule.} Each storage rule has its own trained\npolicy (Section~\\ref{sec:method:training}). The gain of a rule therefore compares\ntwo whole systems, the rule with its policy, and part of it can come from\ntraining. Each controller and rule has one training run, started from the\npolicy of its first run, and several runs were still improving when\ntraining stopped (Figure~\\ref{fig:exp:learning}). So a rule whose policy\ndoes better may only have had a better run, and several runs per rule,\nsome from random weights, would be needed to tell the two apart.\n"+tag("merged from the paragraph One policy per storage rule and the Threats item on the training runs")+"\n"
sec5+="\\paragraph{No memory.} An agent sees little of the past and of where it stands\n(Section~\\ref{sec:method:model}). No controller remembers earlier steps.\nThe decentralised agent sees least, so it loses most from this, since an\nagent that leaves its view is forgotten. Leaving memory out may therefore\nfavour the controllers that see more. An agent also knows its neighbours\nonly by their features, not by which vertex they are. Two places that look\nthe same are treated the same, which lets one policy play every warehouse\nbut hides where in the warehouse an agent stands.\n"+tag("was a Threats item")+"\n"
sec5+="\\paragraph{Work left open at the end of a training episode.} No cost is put on work left open when a training episode is cut.\nThe policy only sees it through the critic, so a policy whose\ncritic is poor may care too little about work it leaves late in an\nepisode. Training episodes of 16\\,000 steps, longer than a test run,\nmake this smaller. In the test, work left open counts as not served.\n"+tag("was a Threats item")
# 5.3 experiments
sec5+="\n\\subsection{The experiments}\n\\label{sec:disc:threats}\n"
wl=L(248,254)
wl=sub(wl,"not how they would do in a setting made for them.","not how they would do in a setting made for them. The load assumed that every controller could keep up, and at 16 agents the learned controllers do not. The storage values were set by sweeps of Token Passing too, and they may suit a planner better than a learned controller.\n% [A268] the load sentence is from the cut paragraph The load, the storage values sentence from a Threats item")
sec5+=wl+"\n\n"
sec5+="\\paragraph{One load.} RQ2 is tested at one load only. There Token Passing's agents rarely\nstand still, so whether the rule pays for a planner in fuller aisles stays\nopen.\n\n"
sec5+="\\paragraph{One family of layouts.} Every warehouse comes from one generator, and gives each agent 16\nwalkable vertices and each dock two agents. The results hold for that\nfamily of layouts, not for warehouses of another shape. Neither ratio is\nvaried, so whether the result depends on them is open.\n\n"
sec5+="\\paragraph{Shipments owed at the end of a run.} A shipment is created only once the last unit of its order reaches\nthe workstation. A fleet that falls behind therefore owes shipments that\nare not counted yet, so its served share reads high. A replay of the\norder stream of each test seed counts these owed shipments. At 16 agents\nthey lower the pick share of the learned controllers by 0.04 to 0.08,\nand a run keeps up on at most two fewer of its 20 test seeds. The order\nof the controllers stays the same, except that centralised and section\ncontrol become equal under fixed storage. Token Passing loses less than\n0.01 and keeps up on every test seed, so the main result is not affected.\n% TODO [A112] add centralised demand once it is evaluated (SESSION_CONTEXT.md)\n\n"
sec5+="\\paragraph{The checkpoint.} The checkpoint is chosen on 5 validation seeds, each played for\n16\\,000 steps with no warm-up left out. The test plays 20 other seeds\nfor 10\\,000 steps and leaves the first 5000 out. Every chosen policy\nserved more of the work in validation than in the test, by 0.06 to\n0.26. The seeds and the scored window both differ, so the drop cannot be\nput down to the choice of checkpoint alone. The checkpoint that did best\non 5 seeds may have been lucky on them, and validation also counts the\nfirst steps, before a queue has built up.\n"

out+=sec1+sec2+sec3+sec4+sec5+"\n\\end{document}\n"
open(T+"5.Discussion_tmp.tex","w",encoding="utf-8").write(out)

# ---------- Related Work
RW=open(T+"5.RelatedWork.tex",encoding="utf-8").read()
rel=L(298,321)
rel=sub(rel,"Passing of this thesis is within","Passing used here is within")
add="\n\\section{How the results compare with earlier work}\n\\label{sec:rw:compare}\n"+tag("moved here from the Discussion (Relation to earlier work), the wording is kept except Token Passing of this thesis, which says Token Passing used here. The chapter Related Work reads the thesis against earlier work, so the comparison of the results belongs here")+rel+"\n"
assert RW.count("\\end{document}")==1
RW=RW.replace("\\end{document}",add+"\n\\end{document}")
open(T+"5.RelatedWork_tmp.tex","w",encoding="utf-8").write(RW)
print("ok",len(out.split("\n")))
