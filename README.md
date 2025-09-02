# English to Georgian Transliteration Script

This Python script converts English text into Georgian letters using a simple character mapping.

## Characters Mapping

| English | Georgian |
|---------|---------|
| a       | ა       |
| b       | ბ       |
| g       | გ       |
| d       | დ       |
| e       | ე       |
| v       | ვ       |
| z       | ზ       |
| T       | თ       |
| i       | ი       |
| k       | კ       |
| l       | ლ       |
| m       | მ       |
| n       | ნ       |
| o       | ო       |
| p       | პ       |
| j       | ჟ       |
| r       | რ       |
| s       | ს       |
| t       | ტ       |
| u       | უ       |
| f       | ფ       |
| q       | ქ       |
| R       | ღ       |
| y       | ყ       |
| S       | შ       |
| C       | ჩ       |
| c       | ც       |
| Z       | ძ       |
| w       | წ       |
| w       | ჭ       |
| x       | ხ       |
| j       | ჯ       |
| h       | ჰ       |

## How it Works

1. The script asks the user to enter English text.  
2. Each character is checked against the English character list.  
3. If it exists, it is replaced by the corresponding Georgian character.  
4. Characters not in the mapping remain unchanged.  
5. The resulting Georgian text is printed.

## Example

```terminal
Input:  hello
Output: ჰელლო
```