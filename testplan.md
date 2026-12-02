# test plan

| No. | Test | Data | Input | Expected | Output | Pass/Fail |
|---|---|---|---|---|---|---|
| 1 | Choosing 7 in menu | Invalid | 7 | Asks again | Error message and asks again | Pass |
| 2 | Choosing 1 in menu | Normal | 1 | Shows all loans in the file | Shows loans in the wrong format | Fail |
| 3 | Entering full name or 0 to go back to menu | Normal | Sbusiso Jean Mzwandile Msimanga | Ask about the equipment type| Ask about the equipment type | Pass |
| 4 | Entering full name or 0 to go back to menu | Normal | 0 | Returns to menu | Ends program | Fail |
| 5 | Entering full name or 0 to go back to menu | Invalid | 1 | Asks again | Asks about the equipment type | Fail |
| 6 | Entering equipment type(Ipad, Laptop, Arduino) | Normal | Ipad | Ask for the equipment id | Ask about the equipment id | Pass |
| 7 | Entering equipment type(Ipad, Laptop, Arduino) | Invalid | Laaptop | Error message and asks again | Error message and asks again | Pass | 
| 8 | Ask how many days is the loan(between 1-7 days) | Normal | 4 | Displays equipment has been loaned out | Returns to menu | Fail |
| 9 | Ask how many days is the loan(between 1-7 days) | Boundary | 1 | Displays equipment has been loaned out | Returns to menu | Fail |
| 10 | Ask how many days is the loan(between 1-7 days) | Invalid | 8 | The day has to be between 1 and 7 inclusive. | The day has to be between 1 and 7 inclusive. | Pass |
| 11 | Ask how many days is the loan(between 1-7 days) | Invalid | abc | Please type a whole number, for example 5. | Please type a whole number, for example 5. | Pass |
| 12 | Return loan with name and equipment id | Normal | Sbusiso Jean Mzwandile Msimanga, 111 | Equipment has been returned by Sbusiso Jean Mzwandile Msimanga |  Displays equipment has been returned by Sbusiso Jean Mzwandile Msimanga | Pass |
| 13 | Return loan with name and equipment id | Invalid | Sbusiso Jeat Mzwandilo Msimango, 100 | Could not find a student with the equipment id entered | Could not find a student with the equipment id entered | Pass |
| 14 | Search for a current loan and check the days left us full name and student id | Normal | Sbusiso Jean Mzwandile Msimanga, 111 | Ipad of equipment id: 9 is loaned to Sbusiso Jean Mzwandile Msimanga with 10 days left | Displays couple of equipment not found messages and last message is the correct message | Fail |
| 15 | Search for a current loan and check the days left us full name and student id | Normal | Sbusiso Jean Mzwandile Msimanga, 100 | Equipment not found | Displays couple of equipment not found messages | Fail |

