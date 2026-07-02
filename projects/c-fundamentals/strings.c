// creating a dynamic string library: append, 
#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include <string.h>

#undef append

// will be in use only if append is not in the string library I'm creating
#ifndef APPEND
#define APPEND append
#endif

char *append(char *word, char *text);

// demonstration of the use of append
int main(int argc, char *argv[])
{
    if (argc != 3)
    {
        printf("Usage: ./strings <word> <append with>.\n");
        return 1;
    }

    char *word = argv[1];
    char *text = argv[2];

    char *newWord = append(word, text);
    printf("%s\n", newWord);

    free(newWord);
    return 0;
}

char *append(char *word, char *text)
{
    int wordlength = strlen(word);
    int textlength = strlen(text);

    char *temp = malloc(wordlength + textlength + 1);

    // check if malloc returned a valid address
    if (temp != NULL)
    {
        strcpy(temp, word);
        while ((temp[wordlength] = *text) != '\0')
        {
            wordlength++;
            text++;
        }
    }
    else
    {
        return NULL;
    }
    return temp;
}

