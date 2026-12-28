NUM = 26
TITLE = "Les rêves en prison"
NEXT = "Les rêves de Pharaon"
FRISE = None

def plan(tl):
    tl.shot('P01'); tl.say('n01', 0.25); tl.wait(0.35)
    tl.shot('P02'); tl.say('n02', 0.3); tl.wait(0.2)
    tl.shot('P03'); tl.say('n03', 0.3); tl.wait(0.15)
    tl.shot('P04'); tl.say('n04', 0.3); tl.wait(0.15)
    tl.shot('P05'); tl.say('n05', 0.3); tl.wait(0.15)
    tl.shot('P06'); tl.say('n06', 0.3); tl.wait(0.15)
    tl.shot('P07'); tl.say('n07', 0.3); tl.wait(0.3)
    tl.shot('P08'); tl.say('n08', 0.3); tl.wait(0.5)
    tl.shot('P09'); tl.say('n09', 0.3); tl.wait(0.2)
    tl.shot('P10'); tl.say('n10', 0.3); tl.say('n11', 0.4)
    tl.mark('answer'); tl.wait(3.0)
    tl.shot('ENDCARD'); tl.wait(4.0)
    tl.quiz = [tl.end('n11') - 0.45]
