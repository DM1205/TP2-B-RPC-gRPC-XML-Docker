import csv
import xml.etree.ElementTree as ET

csv_input = "sales_data.csv"
xml_output = "sales_data.xml"

root = ET.Element("vendas")

with open(csv_input, encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        venda = ET.SubElement(root, "venda")
        for field in reader.fieldnames:
            elemento = ET.SubElement(venda, field)
            elemento.text = row[field]

tree = ET.ElementTree(root)
tree.write(xml_output, pretty_print=True, encoding="utf-8", xml_declaration=True)
print(f"Ficheiro XML gerado: {xml_output}")
