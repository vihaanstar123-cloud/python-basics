name = input("Enter your real name,Agent: ")
gadget = input("Enter your favorite gadget: ")

agent_number = 7
speed_rating = 9.5
mission_count = 12
height_m = 1.65
is_active = True

print(f'Name: {name} --> type: {type(name)}')
print(f'Gadget: {gadget} --> type: {type(gadget)}')
print(f'Agent Number: {agent_number} --> type: {type(agent_number)}')
print(f'Speed Rating: {speed_rating} --> type: {type(speed_rating)}')
print(f'Mission Count: {mission_count} --> type: {type(mission_count)}')
print(f'Height(m): {height_m} --> type: {type(height_m)}')
print(f'Is Active: {is_active} -->type: {type(is_active)}')


agent_number_text = str(agent_number)
mission_count_text = str(mission_count)
speed_rating_text = str(speed_rating)
status_text = str(is_active)

print(f'Agent number as text: {agent_number_text} --> type: {type(agent_number_text)}')
print(f'Mission count as text: {mission_count_text} --> type: {type(mission_count_text)}')
print(f'Speed rating as text: {speed_rating_text} --> type: {type(speed_rating_text)}')
print(f'Status as text: {status_text} --> type: {type(status_text)}')

first_three = name[0:3]
last_letter = name[-1:]
code_name = first_three+last_letter
print(f'First three letters of name: {first_three}')
print(f'Last letter of name: {last_letter}')
print(f'Secret Codename: {code_name}')

rg = gadget[::-1]
print(f'Reversed gadget name: {rg}')
bl1 = "AGENT"+code_name.upper()
bl2 = "ID"+agent_number_text + " |MISSIONS:" + mission_count_text
bl3 = "SPEED:"+speed_rating_text+"|ACTIVE: "+status_text
bl4 = "SECRET GADGET CODE: "+rg.upper()
print("")
print("======SECRET AGENT BADGE ========")
print(bl1)
print(bl2)
print(bl3)
print(bl4)
print("==================================")