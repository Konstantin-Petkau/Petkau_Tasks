import string


def CeasarCipher(modeOfWorking, textVariable, stepCipher):
    resultTextVariable = ""
    ascii_lowercase_ruVariable = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
    textVariable = textVariable.lower()
    if modeOfWorking == 1:
        for i in range(0, len(textVariable)):
            if textVariable[i] in ascii_lowercase_ruVariable:
                resultTextVariable += ascii_lowercase_ruVariable[ascii_lowercase_ruVariable.index(textVariable[i]) + stepCipher]
            else:
                resultTextVariable += string.ascii_lowercase[string.ascii_lowercase.index(textVariable[i]) + stepCipher]
    else:
        for i in range(0, len(textVariable)):
            if textVariable[i] in ascii_lowercase_ruVariable:
                resultTextVariable += ascii_lowercase_ruVariable[ascii_lowercase_ruVariable.index(textVariable[i]) - stepCipher]
            else:
                resultTextVariable += string.ascii_lowercase[string.ascii_lowercase.index(textVariable[i]) - stepCipher]
    return resultTextVariable


modeOfWorkingDict = {"зашифровать": 1, "расшифровать": 0}
modeOfWorking = str(input("Зашифровать или расшифровать? "))
stepCipher = int(input("Какой шаг? "))
textVariable = str(input("Текст: "))
print(CeasarCipher(modeOfWorkingDict[modeOfWorking], textVariable, stepCipher))