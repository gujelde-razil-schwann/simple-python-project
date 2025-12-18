import random #module

symbols = ["QuestionMark", "Silcrow", "ExlamationMark", "Asterism", "Ampersand", "MultiplicationSign", "Apostrophe", "Plus-MinusSign", "GreaterThan", "AngleBrackets", "Hyphen", "LessThan", "Comma", "CurlyBraces", "Ellipsis", "SquareBracket", "Percent", "Equal", "Hash", "Colon", "Slash", "InvertedExclamationMark", "Semicolon", "AlmostEqualTo", "Parentheses", "InvertedQuestionMark", "FullStop", "QuotationMark"]

result = random.choice(symbols)

guess = str(input("GUESS THE SYMBOL FROM THE PROVIDED LIST \n 1.QuestionMark\n 2. Silcrow\n 3. ExlamationMark\n 4. Asterism\n 5. Ampersand\n 6. MultiplicationSign\n 7. Apostrophe\n 8. Plus-MinusSign\n 9. GreaterThan\n 10. AngleBrackets\n 11. Hyphen\n 12. LessThan\n 13. Comma\n 14. CurlyBraces\n 15. Ellipsis\n 16. SquareBracket\n 17. Percent\n 18. Equal\n 19. Hash\n 20. Colon\n 21. Slash\n 22. InvertedExclamationMark\n 23. Semicolon\n 24. AlmostEqualTo\n 25. Parentheses\n 26. InvertedQuestionMark\n 27. FullStop\n 28. QuotationMark\n"))

if guess == result:
    print("CORRECT")
else:
    print("INCORRECT")
    print("The correct answer was :" , result)