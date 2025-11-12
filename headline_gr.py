# infinte loop code 

# import random

# subject = [
#     "ayan"
#     "riyan"
#     "soham"
#     "kabo"
#     "revdi" 
#     "mamu"
#     "juliyo"
# ]

# action = [
#     "sex with {subjects}"
#     "play with {subjects} "
#     "stand with {subjects}"
#     "sing with {subjects}"
#     "romance with {subjects}"
# ]

# places = [
#     "At kara pane "
#     "At club 36 e "
#     "At sabubin ni hoj ma "
#     "At home "
#     "At rajkot love garden ma "
# ]

# # start the headline generation loop
# while True:
#      subject = random.choice(subject)
#      action = random.choice(action)
#      places = random.choice(places)

#      headline = (f"Breaking news:{subject}{action}{places}")
#      print(headline)








# # For Loop (Generate Fixed Number of Headlines)
# import random

# subject = [
#     "ayan",
#     "riyan",
#     "soham",
#     "kabo",
#     "revdi", 
#     "mamu",
#     "juliyo"
# ]

# action = [
#     " sex with {subjects}",
#     " play with {subjects}",
#     " stand with {subjects}",
#     " sing with {subjects}",
#     " romance with {subjects}"
# ]

# places = [
#     " At kara pane",
#     " At club 36 e",
#     " At sabubin ni hoj ma",
#     " At home",
#     " At rajkot love garden ma"
# ]

# # 5 baar loop chalao aur phir ruk jao
# for i in range(5):
#     chosen_subject = random.choice(subject)
#     chosen_action = random.choice(action)
#     chosen_places = random.choice(places)

#     # Subject ko action string mein replace karna
#     final_action = chosen_action.replace("{subjects}", chosen_subject)

#     # Headline generate karna
#     headline = (f"Breaking news: {chosen_subject}{final_action}{chosen_places}")
#     print(headline)

# # Loop rukne ke baad yeh message print hoga
# print("\n--- Headline generation complete. ---")