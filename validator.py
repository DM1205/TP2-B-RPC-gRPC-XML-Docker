from lxml import etree

xml_path = "sales_data.xml"
xsd_path = "sales_data.xsd"

def validar_xml(schema_file, xml_file):
    with open(schema_file, "rb") as xsd_f:
        xmlschema_doc = etree.parse(xsd_f)
        xmlschema = etree.XMLSchema(xmlschema_doc)
    with open(xml_file, "rb") as xml_f:
        xml_doc = etree.parse(xml_f)
    if xmlschema.validate(xml_doc):
        print("O XML está válido segundo o XSD!")
        return True
    else:
        print("O XML está inválido segundo o XSD!")
        for erro in xmlschema.error_log:
            print("Erro:", erro)
        return False

if __name__ == "__main__":
    resultado = validar_xml(xsd_path, xml_path)
