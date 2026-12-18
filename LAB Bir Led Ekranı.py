
digits = [
    '1111110',
    '0110000',
    '1101101',
    '1111001',
    '0110011',
    '1011011',
    '1011111',
    '1110000',
    '1111111',
    '1111011'
]

def print_number(num):
    lines = ["", "", "", "", ""]

    for digit in str(num):
        d = digits[int(digit)]

        pattern = [
            "###" if d[0] == '1' else "   ",
            ("#" if d[5] == '1' else " ") + " " + ("#" if d[1] == '1' else " "),
            "###" if d[6] == '1' else "   ",
            ("#" if d[4] == '1' else " ") + " " + ("#" if d[2] == '1' else " "),
            "###" if d[3] == '1' else "   "
        ]

        for i in range(5):
            lines[i] += pattern[i] + " "

    for line in lines:
        print(line)


number = input("Enter the number you wish to display: ")

if number.isdigit():
    print_number(number)
else:
    print("Please enter a non-negative integer!")
