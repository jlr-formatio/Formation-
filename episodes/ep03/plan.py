"""Épisode 3 — minutage. Chaque say() pose une réplique ; shot() commence un plan."""
NUM = 3
TITLE = "À l'image de Dieu"
NEXT = "le jardin d'Éden"
FRISE = {'days': [5, 6], 'already': 5, 'quiz': [5, 6], 'on_from': 'P12'}

def plan(tl):
    tl.shot('P01'); tl.say('n01', 0.7); tl.say('n02', 0.7); tl.wait(0.9)
    tl.shot('TITLE'); tl.wait(5.0)
    tl.shot('P02'); tl.say('n03', 0.6); tl.say('n04', 0.6); tl.wait(0.4)
    tl.shot('P03', 0.2); tl.say('n05', 0.6); tl.say('g01', 0.5); tl.wait(0.1)
    tl.shot('P04', 0.4); tl.say('n06', 0.7); tl.say('n07', 0.6); tl.say('n08', 0.8); tl.wait(0.8)
    tl.shot('P05'); tl.say('n09', 0.7); tl.say('g02', 0.5); tl.wait(0.1)
    tl.shot('P06', 0.5); tl.say('n10', 0.8); tl.say('n11', 0.9); tl.wait(0.6)
    tl.shot('P07'); tl.say('n12', 0.6); tl.say('g03', 0.4); tl.say('n13', 0.5); tl.wait(0.6)
    tl.shot('P08'); tl.say('n14', 0.6); tl.wait(0.6)
    tl.shot('P09'); tl.say('n15', 0.6); tl.say('n16', 0.6); tl.wait(0.7)
    tl.shot('P10'); tl.say('n17', 0.6); tl.say('n18', 1.2); tl.wait(1.3)
    tl.shot('P11'); tl.say('n19', 0.8); tl.say('n20', 0.7); tl.say('n21', 0.8); tl.wait(0.6)
    tl.shot('P12'); tl.say('n22', 0.7)
    tl.mark('sus_a', 0.2); tl.mark('sus_b', 1.2)
    tl.say('n23', 1.0); tl.say('n24', 0.7); tl.say('n25', 0.5)
    tl.mark('answer'); tl.wait(3.2)
    tl.shot('ENDCARD'); tl.wait(6.0)
    tl.refrain_ids = ['n18']
    tl.extra_dings = [tl.end('n22') - 0.35]
    tl.quiz = [tl.end('n24') - 0.45, tl.end('n25') - 0.35]
