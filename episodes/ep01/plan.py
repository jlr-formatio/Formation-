"""Épisode 1 — minutage. Chaque say() pose une réplique ; shot() commence un plan."""
NUM = 1
TITLE = 'Que la lumière soit !'
NEXT = 'les jours 4 et 5'
FRISE = {'days': [0, 1, 2], 'already': 0, 'quiz': [0, 1, 2], 'on_from': 'P14'}

def plan(tl):
    tl.shot('P01'); tl.say('n01', 1.5); tl.say('n02', 0.9); tl.wait(0.8)
    tl.shot('TITLE'); tl.wait(5.0)
    tl.shot('P03'); tl.say('n03', 0.6); tl.say('n04', 0.6)
    tl.shot('P04', 0.2); tl.say('n05', 0.6)
    tl.shot('P05', 0.3); tl.say('n06', 0.7); tl.wait(3.0)
    tl.shot('P06'); tl.say('n07', 0.5); tl.say('g01', 1.0)
    tl.mark('light', 0.1); tl.wait(2.1); tl.say('n08', 0.0)
    tl.shot('P07', 0.5); tl.say('n09', 0.9); tl.say('n10', 0.9); tl.wait(1.3)
    tl.shot('P08'); tl.say('n11', 0.6)
    tl.shot('P09', 0.3); tl.say('n12', 1.0); tl.say('n13', 0.9); tl.wait(1.3)
    tl.shot('P10'); tl.say('n14', 0.6); tl.say('g02', 0.35)
    tl.shot('P11', 0.2); tl.say('n15', 0.6); tl.say('n16', 0.6); tl.say('n17', 0.6); tl.wait(1.2)
    tl.shot('P12'); tl.say('g03', 0.6); tl.say('n18', 0.5)
    tl.shot('P13', 0.3); tl.say('n19', 0.6); tl.say('n20', 0.6); tl.say('n21', 0.9); tl.wait(1.3)
    tl.shot('P14'); tl.say('n22', 0.6); tl.say('n23', 0.6)
    tl.mark('sus_a', -0.4); tl.mark('sus_b', 0.8)
    tl.say('n24', 0.8); tl.say('n25', 0.7); tl.say('n26', 0.5)
    tl.mark('answer'); tl.wait(3.2)
    tl.shot('ENDCARD'); tl.wait(6.0)
    tl.refrain_ids = ['n10', 'n13', 'n21']
    tl.quiz = [tl.end('n25') - 0.45, tl.place['n26'] + 0.8, tl.end('n26') - 0.35]
