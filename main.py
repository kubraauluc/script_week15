import random

chamber_list = []
for i in range(6):
    choosen = input("type prisons name")
    print("{} goes to gas chamber.".format(choosen))
    # chamber_list = [] #list (vay, şaka) ##sakın ha sakın bunu for döngüsünün içine yazmıyorsun çünkü yazınca herr seferinde sıfırlanmış oluyo liste akıllım
    chamber_list.append(choosen)
    print(chamber_list)

## şey şey şey şey ya, ben büyüyorum
    ##insanlıktan da çıkma o kadar da değil. çok yaşa

bullet_in = random.randint(1, 6)
print(f"{bullet_in} mermi burda") #check

alive = []
who = 0
shot_at = 1
is_gun_fired = False
while is_gun_fired == False:
    if shot_at == bullet_in:
        print(f"{chamber_list[who]}, öldün çık")
        died = chamber_list[who]
        alive = [h for h in chamber_list if h != died]
        is_gun_fired = True
    else:
        print(f"{chamber_list[who]}, kurtuldun")
        alive.append(chamber_list[who])
    shot_at += 1
    who += 1






# arkadaş kendini izah edememiş olabilir

# hiç beklenmedik bir anda, çıktı gerçekler ortaya
# sustu şu engin gökler, hazırlanmak için fırtınaya

# başardım oldu derken, kalakaldım bir savaşın ortasında
## farklı bir melodi lazım ya
