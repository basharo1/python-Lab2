import xml.etree.ElementTree as ET

tree = ET.parse("currency.xml")
root = tree.getroot()

currency_dict = {}
for valute in root.findall("Valute"):
    name = valute.find("Name").text
    value = valute.find("Value").text
    currency_dict[name] = value

print("Currency Dictionary :")
for k, v in currency_dict.items():
    print(f"{k}: {v}")
