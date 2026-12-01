#include <stdio.h>
#include <math.h>

#define inpt "rotations.txt"
int count();
int rt_left(int c, int n);
int rt_right(int c, int n);
void rotate(int *c, char d, int n);
struct rotation
{
    char direction;
    int number;
};
void make_array(struct rotation arr[]);
int increment(int n);

int main()
{
    /* Count amount of input,
     make an array, 
     read all that input and put it in array,
     go through each item and adjust dial accordingly
     We only need to track 0 -one position.
     First of the array = direction.
     2nd and 3rd (if two digit) are numbers, convert to num.
     then adjust dial accordingly.

     Dial has 100 digits, if we go left, it's to a lower number
     0-99,
     if we go left from 0, it'll go from 99.

     therefore, always subtract, if number less than zero, subtract from 100 (i.e 100 - resultant [current place - subtractor])
    
     if we go right from 99, it'll go towards 0 again.
     99 + 1 = 0
     if number > 99 then
     100 - resultant (current place + addititor) 
     */
    // current postition 
    int pos = 50;
    int p_ini = 50;
    int n = count();
    // array with n rotations. 
    struct rotation arr[n]; 
    make_array(arr);
    for (int i = 0; i < n; i++)
    {
        rotate(&pos, arr[i].direction, arr[i].number);
        /*While going left, we pass 0 when the pos final is > pos initial, 
        while going right, we pass 0 when pos final is < pos initial
        Checking here will be problematic, since this is only the final after disregarding the hundreds.
        */
        
        if (arr[i].direction == 'L' && (p_ini < pos || pos == 0) &&  p_ini != 0)
        {
            increment(1);
        }
        else if (arr[i].direction == 'R' && (p_ini > pos || pos == 0) && p_ini != 0)
        {
            increment(1);
        }
        p_ini = pos;        
    }
    printf("%i\n", increment(0));
    return 0;
}
int increment(int n)
{
    static int combination = 0;
    combination+= n;
    return combination;
}
int count()
{
    FILE *input  = fopen(inpt, "r");
    char c;
    int n = 0;
    while (fread(&c, 1, 1, input) > 0)
    {
        n += (c == '\n');
    }
    fclose(input);
    return n;
}

int rt_left(int c, int n)
{
    c = c - n%100; // last two digits matter
    increment(n/100);
    if (c < 0)
    {
        c = 100 +c;
    }
   /*

        50 - 20 = 30,
        100 - 20 = 80 so incorrect.
        0 - 20 = 80,
        recursively add until it corrects?
        0 - 101 = -101 + 100 = 1, should be 99?,
        or just subtract the last two digits?
        Just subtract the last two digits, it'll go a 360 at the hundreds. Similar to going -k360 in degree conversions.
    */
    return c;    
}

int rt_right(int c, int n)
{
    c = c +n%100; // last two digits matter
    increment(n/100);
    if (c >= 100)
    {
        c = c - 100;
    }
    return c;    
}

void make_array(struct rotation arr[])
{

    // index
    int i = 0;
    // every char
    char c;
    // postion in line.
    int p = 0;

    FILE *input  = fopen(inpt, "r");
    while (fread(&c, 1, 1, input) > 0)
    {
        if(c == '\n')
        {
            // if newline, increment index, set line pos to zero.
            i++;
            p=0;
            continue;
        }
        // if position in new line == 0, that's the direction, initialize number to zero in the meantime.
        // Also, increment after setting.
        if (p == 0)
        {
            arr[i].direction = c;
            arr[i].number = 0;
            p++;

        }
        else // it's the number
        {
            arr[i].number = arr[i].number*((int)pow(10, p)) + (c -48); // Ascii to decimal is ascii -48 
        }
        
    }
    
    fclose(input);
}
void rotate(int *c, char d, int n)
{
    if(d == 'L')
        *c = rt_left(*c, n);
    else
        *c = rt_right(*c, n);
}
