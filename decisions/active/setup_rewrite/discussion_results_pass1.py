T="/home/bjarkek/Documents/thesis/thesis/Chapters/"
def sub(t,o,n):
    assert t.count(o)==1,(t.count(o),o[:70]); return t.replace(o,n)
D=open(T+"5.Discussion.tex",encoding="utf-8").read()
# E1 cut the old first part (heading, What was expected, the window paragraph, The load) up to Why adaptation helps
s=D.index("\\section{What was expected and what was found}")
e=D.index("\\paragraph{Why adaptation helps.}")
removed=D[s:e]
D=D[:s]+"\\section{Why storage adaptation helps}\n% [A265] the section What was expected and what was found is cut. The hypotheses of the setup are cut (author), and the paragraph retold the results against them. What it said that no other paragraph says is kept below, see MOVES_A265.md\n"+D[e:]
# E3 new paragraph after Why adaptation helps, before the decision time block
anchor="% [A264] moved here from the Results (Costs), the six paragraphs unchanged apart from the first sentence\n\\paragraph{Why decision time grows with the fleet.} The times are in Chapter~\\ref{sec:exp:results} (Figure~\\ref{fig:exp:time}). They follow from how often a % [A157]"
D=sub(D,anchor,"""\\paragraph{The controllers.} The centralised controller sees where every agent is going and can keep agents out of each other's way. The agents it decides for also share one reward, so each decision is judged by an average, and that makes learning noisier. The two effects pull in opposite directions. The decentralised controller reads a window of the same size at every fleet size, so its input looks the same in a larger warehouse. Even so it serves less than the centralised controller at 32 and 64 agents (Chapter~\\ref{sec:exp:results}).
% [A265] the reasons for the two controllers are from the hypotheses of the setup, the last sentence is from the cut paragraph What was expected

% [A264] moved here from the Results (Costs), the six paragraphs unchanged apart from the first sentence
\\section{Why decision time grows with the fleet} % [A265] was a paragraph, now a section of its own
The times are in Chapter~\\ref{sec:exp:results} (Figure~\\ref{fig:exp:time}). They follow from how often a % [A157]""")
# E5 sentence about Token Passing planning ahead goes to the congestion-aware paragraph
D=sub(D,"Token Passing's agents rarely do. % [A179]\n","Token Passing's agents rarely do. Token Passing plans each path ahead, and an agent waits its turn as part of the plan. % [A179] [A264] [A265] the sentence on planning ahead is moved here from the first section, where it explained the same result\n")
# E6 the load
D=sub(D,"So Token Passing keeps up by design. The results","So Token Passing keeps up by design. The load assumed that every controller could keep up, and at 16 agents the learned controllers do not. The results")
open(T+"5.Discussion_tmp.tex","w",encoding="utf-8").write(D)
open("/tmp/claude-1000/s/287922447143/scratchpad/disc_removed.txt","w",encoding="utf-8").write(removed)
# Results one sentence
R=open(T+"5.Results.tex",encoding="utf-8").read()
R=sub(R,"What the findings mean, and whether the expectations held, is the work of the Discussion (Chapter~\\ref{sec:exp:discussion}).","What the findings mean is the work of the Discussion (Chapter~\\ref{sec:exp:discussion}).")
open(T+"5.Results_tmp.tex","w",encoding="utf-8").write(R)
print("ok")
