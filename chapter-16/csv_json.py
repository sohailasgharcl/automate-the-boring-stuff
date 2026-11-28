#reader object

import csv 
exampleFile = open("D:/my_skills/dev/backend_roadmap/python/ABSP/example.csv")
exampleReader = csv.reader(exampleFile)
exampleData = list(exampleReader)
print(exampleData)
print(exampleData[5][2])


#implementing for loop
exampleFile = open("D:/my_skills/dev/backend_roadmap/python/ABSP/example.csv")
exampleReader = csv.reader(exampleFile)
for row in exampleReader:
    print("Row #" + str(exampleReader.line_num) + " " + str(row))

#writer object, the delimiter, the lineterminator
outputFile = open("D:/my_skills/dev/backend_roadmap/python/ABSP/output.csv", "w", newline="")
outputWriter = csv.writer(outputFile,delimiter="\t" , lineterminator="/n/n")
print(outputWriter.writerow(["spam","bacon","eggs"]))
print(outputWriter.writerow([1,3,5,66,7,435,234.43,323]))
outputFile.close()

#DictReader argument
exampleFile1 = open("D:/my_skills/dev/backend_roadmap/python/ABSP/exampleWithHeader.csv")
exampleReader1 = csv.DictReader(exampleFile1)
for row in exampleReader1:
    print(row["Timestamp"],row["Fruit"],row["Quantity"])

#DictWriter argument
outputFile1 = open("D:/my_skills/dev/backend_roadmap/python/ABSP/output1.csv","w", newline="")
outputDictWriter = csv.DictWriter(outputFile1,["Name","Pet","Phone"])
outputDictWriter.writeheader()
print(outputDictWriter.writerow({"Name":"Ali", "Pet":"Dog", "Phone":"0312-8946573"}))
print(outputDictWriter.writerow({"Name":"Mujeeb", "Pet":"Cat", "Phone":"0312-2246573"}))
print(outputDictWriter.writerow({"Name":"Ehsan", "Pet":"Parrot", "Phone":"0312-8936573"}))
outputFile1.close()