NUM = 15
TITLE = "Regarde les étoiles"
NEXT = "Trois visiteurs"
FRISE = None

def plan(tl):
    tl.shot('P01'); tl.say('n01', 0.7); tl.say('n02', 0.6); tl.wait(0.9)
    tl.shot('TITLE'); tl.wait(5.0)
    tl.shot('P02'); tl.say('n03', 0.6); tl.say('g01', 0.4); tl.wait(0.4)
    tl.shot('P03'); tl.say('n04', 0.4); tl.wait(0.6)
    tl.shot('P04'); tl.say('n05', 0.5); tl.say('n06', 0.3); tl.wait(0.5)
    tl.shot('P05'); tl.say('n07', 0.5); tl.wait(0.4)
    tl.shot('P06'); tl.say('n08', 0.5); tl.wait(0.6)
    tl.shot('P07'); tl.say('n09', 0.5); tl.say('g02', 0.4); tl.say('n10', 0.5); tl.wait(0.6)
    tl.shot('P08'); tl.say('n11', 0.5); tl.say('g03', 0.4); tl.wait(0.4)
    tl.shot('P09'); tl.say('n12', 0.4); tl.wait(0.6)
    tl.shot('P10'); tl.say('n13', 0.5); tl.say('g04', 0.3); tl.say('n14', 0.5); tl.wait(0.6)
    tl.shot('P11'); tl.say('n15', 0.6); tl.say('n16', 0.6); tl.wait(0.6)
    tl.shot('P12'); tl.say('n17', 0.6); tl.wait(0.7)
    tl.shot('P13'); tl.say('n18', 0.6); tl.say('n19', 0.6)
    tl.mark('answer'); tl.wait(3.2)
    tl.shot('ENDCARD'); tl.wait(6.0)
    tl.quiz = [tl.end('n19') - 0.45]
