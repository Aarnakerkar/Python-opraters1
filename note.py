amount=int(input("plese enter the amount for withdraw-"))
note1=amount//100
note2=(amount%100)//50
note3=((amount%100)%50)//10
print("notes of 100rupee",note1)
print("notes of 50rupee",note2)
print("notes of 10rupee",note3)