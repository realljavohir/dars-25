# royhat = [
#             ["Uzum", "Olma", "Behi", "Xurmo"],
#             ["Fanta", "Pepsi", "Sprite", "Coke"]
#         ]
# print(royhat[0][2])
# print(royhat[1][1])
# print(royhat[1][2][2:4])

# royhat = [
#             ["Uzum", "Olma", "Behi", "Xurmo"],
#             ["Fanta", "Pepsi", "Sprite", "Coke"]
#         ]
# royhat[0] = royhat[0][-1::-1]
# royhat[1] = royhat[1][-1::-1]
# print(royhat)

# royhat = [
#             ["uzum", "olma", "behi", "xurmo"],
#             ["fanta", "pepsi", "sprite", "coke"]
#         ]
# royhat = [[royhat[0][0].capitalize(), royhat[0][1].capitalize(), royhat[0][2].capitalize(), royhat[0][3].capitalize()] , [royhat[1][0].capitalize(), royhat[1][1].capitalize(), royhat[1][2].capitalize(), royhat[1][3].capitalize()]]
# print(royhat)

# royhat = [
#             ["muzu", "amlo", "ineb", "kon"],
#             ["atnaf", "ispep", "etirps", "ekoc"]
#         ]
# royhat = [[royhat[0][0][-1::-1], royhat[0][1][-1::-1], royhat[0][2][-1::-1], royhat[0][3][-1::-1]], [royhat[1][0][-1::-1], royhat[1][1][-1::-1], royhat[1][2][-1::-1], royhat[1][3][-1::-1]]]
# print(royhat)

# royhat = [
#             ["1", "", ""],
#             ["", "5", ""],
#             ["", "", "9"]
#         ]
# royhat[0][1] = "2"
# royhat[0][2] = "3"
# royhat[1][0] = "4"
# royhat[1][2] = "6"
# royhat[2][0] = "7"
# royhat[2][1] = "8"
# print(royhat[0])
# print(royhat[1])
# print(royhat[2])

# royhat = [
#             ["1", "", ""],
#             ["", "5", ""],
#             ["", "", "9"]
#         ]
# royhat[0][1] = royhat[0][1].replace("", "2")
# royhat[0][2] = royhat[0][2].replace("", "3")
# royhat[1][0] = royhat[1][0].replace("", "4")
# royhat[1][2] = royhat[1][2].replace("", "6")
# royhat[2][0] = royhat[2][0].replace("", "7")
# royhat[2][1] = royhat[2][1].replace("", "8")
# print(royhat[0])
# print(royhat[1])
# print(royhat[2])

# royhat = [0, 5, 2, 2]
# royhat = str(royhat[2]) + str(royhat[0]) + str(royhat[-1]) + str(royhat[1])
# print(royhat)

royhat = [
            ["1", "9", "4", "7"],
            ["8", "2", "2", "1"],
            ["6", "1", "3", "7"],
            ["2", "3", "1", "2"]
        ]
qoshuv = int(royhat[0][0]) + int(royhat[1][0]) + int(royhat[2][0]) + int(royhat[3][0])
ayiruv = int(royhat[0][1]) - int(royhat[1][1]) - int(royhat[2][1]) - int(royhat[3][1])
kopaytiruv = int(royhat[0][2]) * int(royhat[1][2]) * int(royhat[2][2]) * int(royhat[3][2])
boluv = int(royhat[0][3]) / int(royhat[1][3]) / int(royhat[2][3]) / int(royhat[3][3])
print(f"{qoshuv}, {ayiruv}, {kopaytiruv}, {boluv}")