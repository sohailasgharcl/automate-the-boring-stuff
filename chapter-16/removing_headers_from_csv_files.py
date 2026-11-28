import csv, os
os.makedirs("headerRemoved", exist_ok=True)

#loop thorugh every file in the current working directory
for csvFilename in os.listdir("."):
    if not csvFilename.endswith(".csv"):
        continue
    print("Removing header from " + csvFilename + "...")

#read the csv file in (skipping first row)
    csvRows = []
    csvFileObj = open(csvFilename)
    readerObj = csv.reader(csvFileObj)
    for row in readerObj:
        if readerObj.line_num == 1:
            continue
        csvRows.append(row)
    csvFileObj.close()

#write out the csv files
    csvFileObj = open(os.path.join("headerRemoved", csvFilename), "w", newline="")
    csvWriter = csv.writer(csvFileObj)
    for rows in csvRows:
        csvWriter.writerow(rows)
    csvFileObj.close()
