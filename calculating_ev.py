#returns array of cards that bust a dealers hand, 
# an array of cards that make a dealers hand,
# and an array of cards that let the dealer hit still


def calc_draws(hand_value):
    bust = []
    made = []
    hittable = []
    suit = [1,2,3,4,5,6,7,8,9,10,10,10,10]
    if hand_value >= 17:
        return bust, made, hittable  # instead of returning None
    else:
        for i in suit :
            draw_value = hand_value + i 
            if draw_value > 21:
                bust.append(i)
            elif draw_value >= 17:
                made.append(i)
            else:
                hittable.append(i)
    
    return bust, made, hittable


def ev(upcard: int):

        
    #ev = (x)(P1)+(y)(P2)
    #blackjack has 1 to 1 payout
    #(x = 1, y = -1) because if you win the hand the payout is 1 to 1, if you win you gain your bet, if you lose you lose your bet 
    #P1 = percentage of cards that make the dealer bust and you win
    #P2 = the chancethe dealer makes their hand and you lose
    
        #helper function
    def ev_calc(bust,make):
        intBustCards = len(bust)
        intMakeCards = len(make)

        decEV = (intBustCards-intMakeCards)/13
        return round(decEV,5)
    
    #stores all EVs before including hit cards
    EV_dict ={}

    true_ev_dict = {}
    #loop that runs through all possible down cards
    for i in range(10,0,-1):
        Potential_hand = upcard + i
        bust, made, hittable = calc_draws(Potential_hand)
        Potential_hand_ev_without_hits = ev_calc(bust,made)
        EV_dict[Potential_hand] = Potential_hand_ev_without_hits
        
    print(EV_dict)

    keys_list = list(EV_dict)

    for idx, key in enumerate(keys_list):
        # Add 1/13 of each left value to current key
        EV_dict[key] += sum(EV_dict[k] / 13 for k in keys_list[:idx])

    print("Updated EV_dict:", EV_dict)
if __name__ == "__main__":
    estimated_value = ev(6)
    # for i in range(4, 17):
    #     bust,made, hittable = calc_draws(i)
    #     print(f"hand value {i}, bust cards for value {bust}, made cards for value {made}, hittable cards for value {hittable}")

