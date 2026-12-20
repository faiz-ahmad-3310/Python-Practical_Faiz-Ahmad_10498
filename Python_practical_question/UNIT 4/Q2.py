# Q 4.2: Structured Data ETL Pipeline (CSV -> JSON & XML) — CSV read/filter, stats, export JSON, XML, and HTML table.
import csv, json, xml.etree.ElementTree as ET
rows = [["ID","Name","Branch","Score","Status"]] + [[i,f"S{i}",["CS","IT","EC"][i%3],40+i*6,"Pass"] for i in range(1,11)]
with open("data.csv","w",newline="") as f: csv.writer(f).writerows(rows)
with open("data.csv") as f: recs = [r for r in csv.DictReader(f) if int(r["Score"])>=70]
with open("out.json","w") as f: json.dump(recs, f, indent=2)
root = ET.Element("Rows"); [ET.SubElement(root,"Row",**r) for r in recs]; ET.ElementTree(root).write("out.xml")
with open("out.html","w") as f: f.write("<table border=1>" + "".join("<tr>"+"".join(f"<td>{v}</td>" for v in r.values())+"</tr>" for r in recs) + "</table>")
print("Filtered:", len(recs))
# Output:
# Filtered: 6