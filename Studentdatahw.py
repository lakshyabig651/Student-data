studentdata={"studentid1":{"name":"bob","class":"8","subject":"math"},"studentid2":{"name":"lucia","class":"7","subject":"science"},"studentid3":{"name":"beckett","class":"9","subject":"english"},"studentid4":{"name":"beckett","class":"9","subject":"english"}}
print(studentdata)
print(studentdata.get("studentid1"))
studendata["studentid5"]=["name":"mark","class":"9","subject":"gym"]
studentdata["subject"]="computers"
cleaned_data={}
seen_records=[]
for studentid, in studentdata.items():
    unique_key=(details["name"],details["class"],details["subject"])
    if unique_key not in seen_records:
        seenkeys.append(unique_key)
        cleaned_data[studentid]=details
for k, v in cleaned_data.items():
    print(k,":",v)
studentdata.pop("studentid4")
print(studentdata)

