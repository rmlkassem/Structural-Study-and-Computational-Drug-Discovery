# Python script to extract unique, non reprtitive residues from the contact file
contact_data = '''
/A HPM 1389 C9   /A GLY 215 CA    0.183    3.577
/A HPM 1389 C38  /A THR 216 CG2   0.166    3.594
/A HPM 1389 C27  /A LEU 193 CD2   0.095    3.545
/A HPM 1389 C7   /A PRO 213 O     -0.024    3.324
/A HPM 1389 N24  /A LYS 161 CD    -0.034    3.554
/A HPM 1389 C32  /A GLN 184 CG    -0.037    3.677
/A HPM 1389 C25  /A LEU 209 CD1   -0.090    3.580
/A HPM 1389 C23  /A PHE 274 CE1   -0.097    3.617
/A HPM 1389 O36  /A LYS 161 NZ    -0.103    2.763
/A HPM 1389 C7   /A ARG 136 NH2   -0.108    3.628
/A HPM 1389 C23  /A VAL 146 CG2   -0.116    3.756
/A HPM 1389 N26  /A LEU 209 CD1   -0.122    3.642
/A HPM 1389 C35  /A TRP 276 CD1   -0.123    3.643
/A HPM 1389 N19  /A LEU 262 CD1   -0.132    3.652
/A HPM 1389 C9   /A ALA 212 O     -0.138    3.438
/A HPM 1389 C35  /A LEU 207 CD1   -0.150    3.790
/A HPM 1389 N17  /A ALA 212 CB    -0.152    3.672
/A HPM 1389 C20  /A LEU 262 CD1   -0.155    3.645
/A HPM 1389 C16  /A ALA 212 O     -0.155    3.335
''' # Example input
lines = contact_data.split('\n')
extracted_data = []

for line in lines:
    if line.startswith("/A"): # this can be changed based on the input
        extracted_columns = line[19:27]
        if(extracted_columns.startswith("HOH")):
            continue
        if extracted_columns not in extracted_data:
            extracted_data.append(extracted_columns)

extracted_data.sort()
for i in extracted_data:
    print(i,end=" ")
