chars = {
    "en": [
        'a','b','g','d','e','v','z','T','i','k','l','m',
        'n','o','p','j','r','s','t','u','f','q','R','y',
        'S','C','c','Z','w','w','x','j','h'
    ],
    "ge": [
        'ა','ბ','გ','დ','ე','ვ','ზ','თ','ი','კ','ლ','მ',
        'ნ','ო','პ','ჟ','რ','ს','ტ','უ','ფ','ქ','ღ','ყ',
        'შ','ჩ','ც','ძ','წ','ჭ','ხ','ჯ','ჰ'
    ]
}

text = input("type english text: ")

result = ""

for ch in text:
    lower_ch = ch
    if lower_ch in chars["en"]:
        idx = chars["en"].index(lower_ch)
        result += chars["ge"][idx]
    else:
        result += ch

print("georgian version:", result)
