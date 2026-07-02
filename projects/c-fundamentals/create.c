#include <stdio.h>
#include <ctype.h>
#include <math.h>
#include <stdlib.h>
#include <stdbool.h>

typedef struct {
    int capacity;
    char* letter;
    int length;
} word;

word* create(void);
int destroy(word* newWord);

int main(void)
{
    word* text = create();

    destroy(text);
    return 0;
}

word* create(void)
{
    word* newWord = malloc(sizeof(word));

    if(newWord != NULL)
    {
        newWord->capacity = 16;
        newWord->length = 0;

        newWord->letter = malloc(newWord->capacity * sizeof(char));

        if(newWord->letter != NULL)
        {
            return newWord;
        }
        else
        {
            free(newWord);
            return NULL;
        }
    }
    else
    {
        return NULL;
    }
}

int destroy(word* newWord)
{
    if (newWord == NULL)
    {
        return 1;
    }

    free(newWord->letter);
    free(newWord);

    return 0;
}