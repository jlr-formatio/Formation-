"""Épisode 2 — minutage. Chaque say() pose une réplique ; shot() commence un plan."""
NUM = 2
TITLE = 'Des lumières dans le ciel'
NEXT = 'les jours 6 et 7'
FRISE = {'days': [3, 4], 'already': 3, 'quiz': [3, 4], 'on_from': 'P14'}

def plan(tl):
    tl.shot('P01'); tl.say('n01', 0.9); tl.say('n02', 0.6); tl.wait(0.9)
    tl.shot('TITLE'); tl.wait(5.0)
    tl.shot('P03'); tl.say('n03', 0.6); tl.say('n04', 0.6); tl.wait(0.3)
    tl.shot('P04', 0.2); tl.say('n05', 0.6); tl.say('g01', 0.5)
    tl.mark('lights', -0.6)
    tl.shot('P05', 0.6); tl.say('n06', 0.9); tl.say('n07', 0.6); tl.wait(0.2)
    tl.shot('P06'); tl.say('n08', 0.6); tl.wait(0.4)
    tl.shot('P07', 0.2); tl.say('n09', 0.6); tl.say('n10', 0.6); tl.wait(0.9)
    tl.shot('P08'); tl.say('n11', 0.6); tl.say('n12', 0.6); tl.say('n13', 0.9); tl.wait(1.3)
    tl.shot('P09'); tl.say('n14', 0.7); tl.say('g02', 0.35); tl.wait(0.2)
    tl.shot('P10', 0.6); tl.say('n15', 1.0); tl.say('n16', 0.6); tl.wait(0.3)
    tl.shot('P11', 0.2); tl.say('n17', 0.6); tl.say('n18', 0.6); tl.wait(0.9)
    tl.shot('P12'); tl.say('n19', 0.6); tl.say('g03', 0.35); tl.wait(0.2)
    tl.shot('P13', 0.6); tl.say('n20', 0.8); tl.say('n21', 0.9); tl.wait(1.3)
    tl.shot('P14'); tl.say('n22', 0.6)
    tl.mark('sus_a', -0.4); tl.mark('sus_b', 0.8)
    tl.say('n23', 0.8); tl.say('n24', 0.7); tl.say('n25', 0.5)
    tl.mark('answer'); tl.wait(3.2)
    tl.shot('ENDCARD'); tl.wait(6.0)
    tl.refrain_ids = ['n13', 'n21']
    tl.quiz = [tl.end('n24') - 0.45, tl.end('n25') - 0.35]
