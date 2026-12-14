from itertools import permutations
from itertools import combinations
from fractions import Fraction
import math
import operator
from collections import Counter
import random
import sys
sys.set_int_max_str_digits(0)
### REPEATED FUNCTIONS TO CALL
def nthprime(n):
    primes = [2]
    candidate = 3
    while len(primes) < n:
        is_prime = True
        for p in primes:
            if p * p > candidate:
                break
            if candidate % p == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(candidate)
        candidate += 2
    return primes[-1]
def sum_of_digits(it_is_a_number):
    series=[int(d) for d in it_is_a_number]
    return sum(series)
def factorial(input):
    j=1
    for i in range(input):
        j=j*(i+1)
    return j
def sum_of_factors(n):
    sum=0
    sqrt=int(n**0.5)
    if n==1:
        sum=1
    else:
        if sqrt**2==n:
            # i.e., if square number
            sum=sum+n**0.5
            for i in range(sqrt-1):
                maybe_factor=i+1
                if n % maybe_factor == 0:
                    sum=sum+maybe_factor+n/maybe_factor
        else:
            for i in range(sqrt):
                maybe_factor=i+1
                if n % maybe_factor == 0:
                    sum=sum+maybe_factor+n/maybe_factor
    sum=int(sum)
    return sum
def is_prime(n):
    prime=1
    sqrt=int(n**0.5)
    if n == 1:
        prime=0
    elif sqrt**2==n:
        prime=0
    else:
        i=2
        while i <= sqrt:
            if n % i == 0:
                prime=0
                break
            i += 1
    return prime
def gcd(a,b):
    # Claude wrote this, thanks
    while b:
        a, b = b, a % b
    return a
def list_primes(n):
    # lists primes up to and including n
    # which should be with Eratosthenes sieve
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i*i, n + 1, i):
                is_prime[j] = False
    return [i for i in range(n+1) if is_prime[i]]
def distinct_primes(n):
    # counts the number of distinct prime factors of n
    total=0
    x=0
    primes=list_primes(n)
    while n>1:
        p=primes[x]
        # test whether divisible by p
        if n % p == 0:
            total += 1
            while n % p == 0:
                n = n//p
        x += 1
    return total
def distinct_primes2(n,primes):
    # counts the number of distinct prime factors of n
    # primes should be list of primes up to n,
    # but this version of the function means that you don't need to compute the list multiple times when you call this function multiple times
    total=0
    x=0
    while n>1:
        p=primes[x]
        # test whether divisible by p
        if n % p == 0:
            total += 1
            while n % p == 0:
                n = n//p
        x += 1
    return total
def binom(n,r):
    if r>n/2:
        r=n-r
    # so r is 'small'
    answer=1
    for i in range(r):
        answer *= (n-i)
    for i in range(r):
        answer = answer // (i+1)
    return answer
def totient(n):
    # there might be a more efficient way of doing this, where we don't compute gcd exactly, we just need != / == 1
    tot = 0
    for i in range(n):
        if gcd(i+1,n) == 1:
            tot += 1
    return tot
def totient_list(n):
    vector = [0] * (n + 1)
    for i in range(n+1):
        vector[i] = i
    for i in range(2,n+1):
        if vector[i] == i:
            for j in range(i,n+1,i):
                vector[j] += -(vector[j] // i)
    # this is wrong, lol
    return vector
###

def very_fun(something_or_other):
    # a test function
    return something_or_other*3
# once you're setup, type `exit()`, hit enter, then up-arrow to `python3 -i projecteuler.py` hit enter to get updated function.

### END OF SPECIAL FUNCTIONS
def even_fibonacci_sum(limit):
    a, b = 0, 1
    even_sum = 0
    # every third Fibonacci number is even
    # oops copilot just wrote this for me
    while b < limit:
        if b % 2 == 0:
            even_sum += b
        a, b = b, a + b
    return even_sum
def largest_prime_factor(n):
    # finding last prime factor. it doesn't work, I think it gets you the second highest prime factor if one exists
    factor=2
    highest_factor=1
    while n > 1:
        if n % factor == 0:
            n = n / factor
            highest_factor = factor
        else:
            factor = factor + 1
    return highest_factor
def palindromes(n):
    # finds largest palindrome made from the product of two numbers, both at most n digits
    largest = 0
    for i in range(pow(10,n),pow(10,n+1)):
        for j in range(pow(10,n),pow(10,n+1)):
            product = i * j
            if str(product) == str(product)[::-1]:
                if product > largest:
                    largest = product
    return largest
def greatest_product_in_series(series, product_length):
    series = [int(d) for d in series]
    i=0
    products = []
    length=len(series)
    while i<length-product_length:
        j=1
        k=0
        while k<product_length:
                j=j*series[i+k]
                k +=1
        products.append(j)
        i +=1
    return max(products)
def sum_of_primes(limit):
    # finds sum of primes less than max
    primes = []
    for p in range(2, limit):
        # test whether p is prime
        stop = 0
        for q in primes:
            if q>p**0.5:
                break
            if p%q==0:
                stop=1
                break
            # if p divisible by q, then stop=1
        if stop == 0:
        # that is, if p is prime
           primes.append(p)
    return sum(primes)
def greatest_product_in_grid(series):
    dimension=20
    series=[int(x) for x in series.split( )]
    products =[]
    # horizontal products
    for i in range(dimension**2):
        row = i//20
        col = i%20
        if col<17:
            prod=series[i]*series[i+1]*series[i+2]*series[i+3]
            products.append(prod)
        if row<17:
            prod=series[i]*series[i+20]*series[i+40]*series[i+60]
            products.append(prod)
        if col<17 and row<17:
            prod=series[i]*series[i+21]*series[i+42]*series[i+63]
            products.append(prod)
        if col>2 and row<17:
            prod=series[i]*series[i+19]*series[i+38]*series[i+57]
            products.append(prod)
    return max(products)
def triangular_factor(size_that_looking_for):
    # trying to find the size of the smallest triangular number with at least 500 factors
    # too computationally expensive for the time being
    found=0
    i=0
    while i>=0:
        triangle=i*(i+1)//2
        # count factors in triangle
        # since f(200)=2015*2016/2, I don't think it's the factor comparison to the desired size that's the problem
        # rather, it must be counting the number of factors..., which here is doing about O(n) flops
        # surely there's a better way...yeah let's get it down to O(n**0.5)...
        # failed before when, um, let's go ceiling, I don't care
        number_of_factors=0
        for j in range(int(triangle**0.5)+1):
            j +=1
            if triangle%j==0:
                number_of_factors +=1
        if 2*number_of_factors>size_that_looking_for:
            found=1
            break
        i +=1
    return triangle
def max_collatz(top):
    lengths = []
    for i in range(top):
        i=i+1
        j=0
        while i!=1:
            if i%2==0:
                i=i//2
            else:
                i=3*i+1
            j += 1
        lengths.append(j)
    max_value=max(lengths)
    return lengths.index(max_value)
def max_path_sum(triangle):
    triangle_length=len(triangle)
    height=int((-1+(1+8*triangle_length)**0.5)//2)
    # given a triangle, find the maximum sum by following a path
    # the input triangle is actually a string, and we need to split it...
    max_so_far = []
    for i in range(height):
        new_max=[]
        for j in range(i+1):
            # choose larger of two (sometimes one) route)s( above it
            # and adding your new number to that larger route
            value=triangle[i*(i+1)//2+j]
            if i==0:
                k=value
            elif j==0:
                k=value+max_so_far[0]
            elif j == i:
                k=value+max_so_far[-1]
            else:
                k = value + max(max_so_far[j-1], max_so_far[j])
            new_max.append(k)
        max_so_far=new_max
    return max(max_so_far)
def handle_pasted_strings(input_string):
    # since whenever I paste stuff from ProjE, I can't paste the text normally, and pasting as a single line ignores the line breaks
    # hmm, hmm. But how do I know where the line breaks are?
    return [int(x) for x in input_string.split()]
    # can break the spaces up, and then break the spaced strings into integers
        # so let me first think of breaking it into lines
        # it'll be 1st, 2nd+3rd, 4th+5th+6th, 7th-10th, etc.
        # but really this is 0th, 1st+2nd, 3rd-5th, 6th-9th, 10th-14th, okay cool
            # except, even then..., right so
            # 0th is characters 0,1
            # 1st+2nd is characters 2,3,(4),5,6
            # 3rd-5th is characters 7,8,(9),10,11,(12),13,14
            # 6th-9th is characters 15,16,(17),18,19,(20),21,22,(23),24,25
    # okay, breaking spaced strings into integers
        # I can break a single spaced string into a list of integers, but how do I break a list of spaced strings into integers?tria
def handle_pasted_triangle_string(idk):
    length=len(idk)
    idk0=[]
    for i in range(length):
        idk1=[int(idk[i][3*j:3*j+2]) for j in range(i+1)]
        idk0.extend(idk1)
    return idk0
def alpha_numeric_sum(input):
    length=len(input)
    total = 0
    for i in range(length):
        alphasum = 0
        word=input[i]
        wordlength=len(word)
        for j in range(wordlength):
            alphasum=alphasum+ord(word[j])-64
        alpha_comp=(i+1)*alphasum
        total = total + alpha_comp
    return total
def abundant_list(max):
    list=[]
    for i in range(max):
        # test whether i+1 is abundant
        sum=sum_of_factors(i+1)-(i+1)
        if sum > i+1:
            list.append(i+1)
    return list
def abundant_absence(max):
    list=abundant_list(max)
    present_list=[]
    length=len(list)
    for i in range(length):
        for j in range(length):  
            if list[i]+list[j] < max + 1:
                present_list.append(list[i]+list[j])
    present_set=set(present_list)
    present_sum=sum(present_set)
    absent_sum=-present_sum+max*(max+1)//2
    return absent_sum
def QPLL(a,b):
    # quadratic prime list length
    # of n^2+an+b
    n=0
    stop=0
    while stop != 1:
        stop=1-is_prime(abs(n**2+a*n+b))
        n += 1
    return n-1
def MLOQP(A,B):
    # max list of quadratic primes
    # A is maximum value of |a|, B is maximum value of |b|
    lengths = 0
    a=-A
    b=-B
    for i in range(2*A+1):
        for j in range(2*B+1):
            if QPLL(-A+i,-B+j)>lengths:
                lengths=QPLL(-A+i,-B+j)
                a=-A+i
                b=-B+j
    return a,b
def FDS(n):
    # factorial digit sum
    sum=0
    N=str(n)
    for i in range(len(N)):
        sum += factorial(int(N[i]))
    return sum
def FDSL(max):
    # factorial digit sum list
    # max is like 10^7, or 10^6 or something
    list=[]
    for i in range(max):
        if i+1 == FDS(i+1):
            j=i+1
            list.append(j)
    return list
def FPS(n):
    # fifth power sum
    sum=0
    N=str(n)
    for i in range(len(N)):
        sum += (int(N[i]))**5
    return sum
def FPS2(max):
    # fifth power sum
    # max is 10^6 or less
    list=[]
    for i in range(max):
        if i+1 == FPS(i+1):
            list.append(i+1)
    return list
def will_self_powers(max):
    # here max=1000
    sum = 0
    for i in range(max):
        sum += (i+1)**(i+1)
    return sum
def coin_sums2(TA):
    total=1
    for i in range(TA//2):
        total += 1
    return total
def coin_sums5(TA):
    total=0
    for i in range(1+TA//5):
        total += coin_sums2(TA-5*i)
    return total
def CS10(TA):
    total=0
    for i in range(1+TA//10):
        total += coin_sums5(TA-10*i)
    return total
def CS20(TA):
    total=0
    for i in range(1+TA//20):
        total += CS10(TA-20*i)
    return total
def CS50(TA):
    total=0
    for i in range(1+TA//50):
        total += CS20(TA-50*i)
    return total
def CS100(TA):
    total=0
    for i in range(1+TA//100):
        total += CS50(TA-100*i)
    return total
def CS200(TA):
    total=0
    for i in range(1+TA//200):
        total += CS100(TA-200*i)
    return total
def CTN(input_list):
    length=len(input_list)
    count=0
    for i in range(length):
        alphasum=0
        word=input_list[i]
        word_length=len(word)
        for j in range(word_length):
            alphasum += ord(word[j])-64
        test=8*alphasum+1
        if int(test**0.5)==test**0.5:
            count += 1
    return count
def GOC(x):
    # testing whether a given odd composite x can be written as the sum of a prime and twice a square
    # easier to look at primes (less dense)
    max=int((x/2)**0.5)
    result=0
    for i in range(max+1):
        y=x-2*(i**2)
        if is_prime(y)==1:
            result=1
            break
    return result
def DPS(m,n):
    # looking for m consecutive integers, each with n distinct prime factors
    # looks like it works for (2,2) and (3,3) but taking far too long for (4,4)
    # (3,4) was possible, but (4,4) is still taking far too long..likely because it's recomputing the primes each time...
    primes=list_primes(10**6)
    i=2
    stop=0
    while stop == 0:
        okay=1
        # x=distinct_primes(i)
        if distinct_primes2(i,primes) == n:
            for j in range(m):
                # y=distinct_primes(i)
                if distinct_primes2(i+j,primes) != n:
                    okay=0
            if okay == 1:
                stop=1
        i += 1
    return i-1
def Euler53(max):
    # wish to check how many pairs (n,r) have binom{n}{r}>10^6 where n≤max
    count=0
    for i in range(max):
        # count how many in the i+1 th row.
        found=0
        j=-1
        while found == 0 and j < i/2:
            j += 1
            if binom(i+1,j)>10**6:
                found=1
        if found == 1:
            # now need to count how many based on j
            count += (i+1-2*j+1)
    return count
def PGBS(string0):
    # product given by string - I think this function works, it seems quick enough...
    answer=[]
    length=len(string0)
    for i in range(length-1):
        a = int(string0[:i+1])
        for j in range(length-(i+1)-1):
            b = int(string0[i+1:i+j+2])
            c = int(string0[i+j+2:])
            if a * b ==c:
                answer.append(c)
    return answer
def Euler32(n):
    # let's say where we're using the digits 1 to n, right?
    products = set()
    for perm in permutations("123456789"):
        string0=''.join(perm)
        for value in PGBS(string0):
            products.add(value)
    return products
def is_palindromic(s):
    # function that checks whether string x is palindromic
    s=str(s)
    return s == s[::-1]
def Euler36(n):
    # where we sum numbers that are palindromic in both decimal and binary, less than n
    total = 0
    for i in range(n):
        if is_palindromic(i) == 1:
            j=bin(i)[2:]
            if is_palindromic(j) == 1:
                total += i
    return total 
def trunca(n,pri):
    # tests whether prime pri is truncatable, and just need pri<=n
    lop=list_primes(n)
    lop_set=set(str(p) for p in lop)
    length=len(lop)
    answer = 0
    pris=str(pri)
    pri_length=len(pris)
    stop = 0
    j = 0
    while stop == 0:
        if pris[:pri_length-j] not in lop_set or pris[j:] not in lop_set:
            stop = 1
        elif j == pri_length-1:
            answer = 1
            stop = 1
        else:
            j += 1
    return answer
def Euler37(n):
    # seeking to find the truncatable primes less than or equal to n
    # so start off with
    lop=list_primes(n)
    lop_set = set(str(p) for p in lop)
    length=len(lop)
    trunc=[]
    for i in range(length):
        # test whether ith prime is truncatable
        i_prime=str(lop[i])
        i_length=len(i_prime)
        stop = 0
        j = 0
        truncatable = 0
        while stop == 0:
            if i_prime[:i_length-j] not in lop_set or i_prime[j:] not in lop_set:
                stop = 1
            elif j == i_length-1:
                truncatable = 1
                stop = 1
            else:
                j += 1
        if truncatable == 1:
            trunc.append(i_prime)
    return trunc
def Euler50(n):
    # do by sum, let's say sqrt(n) is maximum, although that might not strictly be true, it'll work
    maxi=int(n**0.5)
    found = 0
    length = maxi
    lop=list_primes(n)
    i = 0
    while found == 0:
        thesum = sum(lop[i:i+length])
        if thesum>=n:
            length += -1
            i = 0
        elif thesum not in lop:
            # bump up minimum prime
            i += 1
        else:
            found = 1
    return thesum
def Euler49(n):
    # n here is irrelevant, it's just to write a function
    lop=list_primes(10000)[168:]
    # length 1061
    APs=[] # arithmetic progressions
    for i in range(1059):
        first_prime=lop[i]
        j = i + 1
        too_big=0
        while too_big == 0 and j<1061:
            second_prime=lop[j]
            # check whether ith, jth, and forced relative form an AP of primes
            # or rather, check whether forced relative is prime
            third = 2*second_prime-first_prime
            if third > n:
                too_big = 1
            elif third not in lop:
                j += 1
            else:
                AP=[str(first_prime),str(second_prime),str(third)]
                APs.append(AP)
                j += 1
    APs2=[]
    for k in range(42994):
        # which I what I know the length of APs is so far
        triple=APs[k]
        first_set=set(triple[0])
        second_set=set(triple[1])
        third_set=set(triple[2])
        if first_set == second_set and second_set == third_set:
            APs2.append(triple)
    return APs2
def Euler40(n):
    # just to find the nth digit
    # or even, to create the Chamepernowne's using numbers up to and including n
    result=''
    for i in range(n):
        result += str(i+1)
    return result
def pent_list(n):
    # finds first n pentagonal numbers
    pentli=[]
    for i in range(n):
        i += 1
        pentli.append(i*(3*i-1)//2)
    return pentli
def Euler44(n):
    # seeks to find the answer amongst the first n pentagonal numbers
    lop=pent_list(n) # this bit's super quick
    lop_set=set(lop)
    for i in range(n):
        D=lop[i]
        for j in range(n):
            P_j=lop[j]
            if D+P_j in lop_set and D+2*P_j in lop_set:
                return i
            else:
                j += 1
    return 0
def Euler52(n,x):
    sweet_list=[]
    for i in range(x):
        i += 1
        # and need to check multiples of i up to n*i
        okay = 1
        list_of_sets = [set(str(i))]
        for m in range(n):
            if set(str((m+1)*i)) not in list_of_sets:
                okay = 0
        if okay == 1:
            sweet_list.append(i)
    return sweet_list
def Euler55(n,x):
    # finds 'Lychrel' numbers less than or equal to n
    # i.e. those that take more than x steps
    the_list=[]
    for i in range(n):
        i += 1
        j=i
        counter = 0
        found = 0
        while found == 0 and counter < x:
            i=i+int(str(i)[::-1])
            counter += 1
            if str(i) == str(i)[::-1]:
                found = 1
        if found == 0:
            the_list.append(j)
    return the_list
def Euler56(A,B):
    # we already have the function sum_of_digits
    max=0
    for a in range(A):
        a += 1
        for b in range(B):
            b += 1
            c=sum_of_digits(str(a**b))
            if c>max:
                max=c
    return max
def Euler35(n):
    # finds circular primes <n
    lop=list_primes(n)
    le=len(lop)
    the_list=[]
    for i in range(le):
        p=lop[i]
        plen=len(str(p))
        okay = 1
        for j in range(plen-1):
            j += 1
            q = int(str(p)[j:]+str(p)[:j])
            if q not in lop:
                okay = 0
        if okay == 1:
            the_list.append(p)
    return the_list
def Euler97(n):
    # this is silly, let's have n be the power of 2
    answer = 1
    modulus = 10**10
    for i in range(n):
        answer *= 2
        answer = answer % modulus
    answer = 28433*answer+1
    answer =answer % modulus
    return answer
def Euler58(n):
    # for a square of side length n
    # finds the percentage of the numbers along the diagonals which are prime
    # btw, n should be odd
    total=2*n-1
    # prim should be # of primes
    diagonals=[]
    for i in range(3,n+1,2):
        diagonals.append(i**2-3*i+3)
        diagonals.append(i**2-2*i+2)
        diagonals.append(i**2-i+1)
    diagonals_set=set(diagonals)
    primes_set=set(list_primes(n**2))
    prim=len(primes_set.intersection(diagonals_set))
    return prim/total
def is_prime_td(n, small_primes):
    if n < 2:
        return False
    for p in small_primes:
        if p * p > n:
            return True
        if n % p == 0:
            return False
    return True
def Euler58_new():
    small_primes = list_primes(1000000)  # enough for sqrt of corners up to 10^12
    prime_count = 0
    total = 1  # centre (1, not prime)
    s = 1
    while True:
        s += 2
        step = s - 1
        corners = [s**2 - 3*step, s**2 - 2*step, s**2 - step]
        # s**2 itself is always composite so skip it
        total += 4
        for c in corners:
            if is_prime_td(c, small_primes):
                prime_count += 1
        if prime_count / total < 0.1:
            return s
def Euler85(x):
    # actually x is that m,n nonsense...
    desired=2*(10**6)
    for m in range(x,0,-1):
        n=x
        number_of_rectangles=0
        best=0
        while number_of_rectangles <= desired:
            number_of_rectangles=m*(m+1)*n*(n+1)//4
            if abs(desired-number_of_rectangles) < abs(desired-best):
                best=number_of_rectangles
                dimension_one=m
                dimension_two=n
            n += 1
    return best, dimension_one, dimension_two
with open("0099_base_exp.txt", "r") as f:
    lines = f.readlines()
pairs = []
for line in lines:
    a, b = line.strip().split(",")
    pairs.append((int(a), int(b)))
def Euler99(the_list):
    length=len(the_list)
    max=0
    zindex=0
    for i in range(length):
        tuplee=the_list[i]
        thing=tuplee[1]*math.log(tuplee[0])
        if thing>max:
            max=thing
            zindex=i
    return zindex
def Euler87(max):
    # strictly less than max
    sqrt=int(max**(0.5))
    cbrt=int(max**(1/3))
    qtrt=int(max**(0.25))
    ps=list_primes(sqrt)
    cs=list_primes(cbrt)
    qs=list_primes(qtrt)
    squares = [i**2 for i in ps]
    cubes= [i**3 for i in cs]
    fourths = [i**4 for i in qs]
    # right, those are correct
    the_list=[]
    for i in range(len(squares)):
        a=squares[i]
        for j in range(len(cubes)):
            b=cubes[j]
            for k in range(len(fourths)):
                c=fourths[k]
                the_sum=a+b+c
                if the_sum < max:
                    the_list.append(the_sum)
    return len(set(the_list))
def Euler75(limit):
    # finding how mnany integers <= limit can be the perimeter of exactly one integer-sided right-angled triangle
    # we'll start by making a list of perimeters
    # or maybe set up an array?
    counts = [0] * (limit + 1)
    for u in range(1,1+(int((2*limit+1)**0.5)-1)//2):
        for v in range(1,u):
            perimeter_candidate=2*(u**2)+2*u*v
            if perimeter_candidate > limit:
                break
            elif gcd(u,v)>1:
                continue
            elif u % 2 == 1 and v % 2 == 1:
                continue
            else:
                perimeter=perimeter_candidate
                while perimeter <= limit:
                    counts[perimeter] += 1
                    perimeter += perimeter_candidate
    return sum(1 for c in counts if c == 1)
def Euler74_next(starter):
    # we have the factorial function here
    string=str(starter)
    total = 0
    for character in string:
        total += factorial(int(character))
    return total
def Euler74_length(number):
    length = 1
    found = 0
    sequence = [number]
    while found == 0:
        # go to the next one
        number = Euler74_next(number)
        if number in sequence:
            found = 1
        else:
            sequence.append(number)
            length += 1
    return length
def Euler74(limit):
    # looking for numbers that get us to length 60
    # got a function to find a length
    total = 0
    for i in range(limit):
        if Euler74_length(i) == 60:
            total += 1
    return total
def Euler92_next(number):
    # what am I doing?
    total = 0
    for character in str(number):
        total += (int(character))**2
    return total
def Euler92_search(number):
    while number != 1 and number != 89:
        number=Euler92_next(number)
    return number
def Euler92(limit):
    count = 0
    for i in range(1,limit):
        if Euler92_search(i) == 89:
            count += 1
    return count
with open("0059_cipher.txt") as f:
    message = [int(x) for x in f.read().strip().split(",")]
def Euler59(message,key):
    # ord and char
    # I guess...I'll just test some keys?
        # no, I should be...counting characters and getting to them
    # key should be be between 97 and 122
    decoded = []
    total = 0
    for i, value in enumerate(message):
        shift = key[i%len(key)]
        decoded.append(chr(value^shift))
        total += (value^shift)
    return ''.join(decoded), total
def Euler59_help(message,number):
    answer=[]
    for i, value in enumerate(message):
        if i % 3 == number:
            answer.append(value)
    return answer
message1=Euler59_help(message,1)
message2=Euler59_help(message,2)
message0=Euler59_help(message,0)
def Euler59_hack(message):
    counts = [0] * 96
    for i, value in enumerate(message):
        counts[value] += 1
    return counts
counts1=Euler59_hack(message1)
counts2=Euler59_hack(message2)
counts0=Euler59_hack(message0)
def Euler71(limit):
    # first, list all fractions n/d in reduced form with d<=limit
    fractions=[]
    for d in range(1,limit+1):
        for n in range(1,d):
            if gcd(n,d) == 1:
                fractions.append(n/d)
    fractions = sorted(fractions)
    # uhh, what now? find the index of 3/7?
    answer = 0
    found = 0
    while found == 0:
        if fractions[answer] < 0.42857142857142855:
            answer += 1
        else:
            found = 1
    return answer
    # far too computationally expensive...but it does work
def Euler76(number):
    # counting the # of partitions of number
    # a triangular array where for each n, we track the number of partitions with parts of size at most i for i 1 to n
    triangle = [[1]]
    for i in range(2,number+1):
        vector=[1]
        # if the maximum is 1, then there's only one way
        for j in range(2,i):
            # j is the maximum part (from 2 to i-1)
            maxi = i // j
            # number of options for how many times j can appear in a sum to i
            ways = 0
            for k in range(1,maxi+1):
                # 1 to maxi
                new_i = i-j*k
                # so, this is what we're looking for the number of partitions of, _where the maximum part is strictly less than j_
                new_vector=triangle[new_i-1]
                new_max_index=min(j-2,new_i-1)
                for l in range(new_max_index+1):
                    ways += new_vector[l]
            if i % j == 0:
                ways += 1
            vector.append(ways)
        vector.append(1)
            # when the maximum j is i itself, then there can only be one way
        triangle.append(vector)
    # I think triangle is correct
    the_answer=triangle[-1]
    return sum(the_answer)
def Euler77(number):
    # shouldn't this be similar to the above?
    # will do it only working for number>=2
    # and will initialise a bit
    # oh, need to relabel a lot..., yeah can't do it like that...
    p=list_primes(number)
    triangle=[[0]]
    for i in range(2,number+1):
        # i = 2 to number, find the corresponding _vector_ of number of prime partitions summing to i
        vector=[0]
        for j in range(2,i):
            if j not in p:
                vector.append(0)
            else:
                maxi = i // j
                # number of options for how many times j can appear in a sum to i
                ways = 0
                for k in range(1,maxi+1):
                    # 1 to maxi
                    new_i = i-j*k
                    # this is what we're looking for the number of partitions of, _where the maximum part is strictly less than j_
                    new_vector=triangle[new_i-1]
                    new_max_index=min(j-2,new_i-1)
                    for l in range(new_max_index+1):
                        ways += new_vector[l]
                if i % j == 0:
                    ways += 1
                vector.append(ways)
        if i in p:
            vector.append(1)
        else:
            vector.append(0) 
        triangle.append(vector)
    # i think triangle is correct
    return sum(triangle[-1])
def Euler_partition(number):
    # counting the # of partitions of number
    # a triangular array where for each n, we track the number of partitions with parts of size at most i for i 1 to n
    triangle = [[1]]
    partitions = [1]
    for i in range(2,number+1):
        vector=[1]
        # if the maximum is 1, then there's only one way
        for j in range(2,i):
            # j is the maximum part (from 2 to i-1)
            maxi = i // j
            # number of options for how many times j can appear in a sum to i
            ways = 0
            for k in range(1,maxi+1):
                # 1 to maxi
                new_i = i-j*k
                # so, this is what we're looking for the number of partitions of, _where the maximum part is strictly less than j_
                new_vector=triangle[new_i-1]
                new_max_index=min(j-2,new_i-1)
                for l in range(new_max_index+1):
                    ways += new_vector[l]
            if i % j == 0:
                ways += 1
            vector.append(ways)
        vector.append(1)
            # when the maximum j is i itself, then there can only be one way
        triangle.append(vector)
        partition = sum(vector)
        partitions.append(partition)
    # I think triangle is correct
    return partitions
def Euler78Claude():
    p = [1]  # p(0) = 1
    n = 1
    while True:
        total = 0
        k = 1
        while True:
            pent1 = k * (3*k - 1) // 2  # k = 1, 2, 3, ...
            pent2 = k * (3*k + 1) // 2  # k = -1, -2, -3, ...
            if pent1 > n:
                break
            sign = 1 if k % 2 == 1 else -1
            total += sign * p[n - pent1]
            if pent2 <= n:
                total += sign * p[n - pent2]
            k += 1
        total = total % (10**6)
        if total == 0:
            return n
        p.append(total)
        n += 1
def Euler78(number,divisor):
    # sorry, too computationally expensive at the scales we need
    # but the trouble is fundamentally with Euler76 in finding the # of partitions
    # I don't think there's a way to find partition numbers divisible by a certain divisor, other than just computing them
    # oh right, but we don't recompute each time, no?
    triangle = [[1]]
    for i in range(2,number+1):
        vector=[1]
        for j in range(2,i):
            if i % j != 0:
                maxi = i // j
            else:
                maxi = ( i // j ) + 1
            ways = 0
            for k in range(1,maxi+1):
                # 1 to k
                new_i = i-j*k
                new_vector=triangle[new_i-1]
                new_max_index=min(j-2,new_i-1)
                for l in range(new_max_index+1):
                    ways += new_vector[l]
            if i % j == 0:
                ways += 1
            vector.append(ways)
        vector.append(1)
        if sum(vector) % divisor == 0:
            return i
        triangle.append(vector)
    return "oops"
def Euler66_minimal(D):
    # this works, but maybe it's too slow
    if int(D**0.5)**2 == D:
        return 0
    else:
        x = 2
        found = 0
        while found == 0:
            if (x**2-1) % D != 0:
                x += 1
            else:
                ysquared = (x**2-1)/D
                if int(ysquared**0.5)**2 != ysquared:
                    x += 1
                else:
                    found = 1
    return x
def Euler66(maximum):
    results=[]
    for D in range(maximum):
        results.append(Euler66_minimal(D+1))
    return results
def Euler69(maximum):
    best = 0
    best_index = 0
    for i in range(maximum):
        fraction = (i+1)/totient(i+1)
        if fraction > best:
            best = fraction
            best_index = i+1
    return best_index
def Euler73(limit):
    total = 0
    for i in range(2,limit+1):
        total += totient(i)
    return total
def list_of_square_free(n):
    z=list_primes(n)
    # now we need to add in multiples of two primes, three primes, and so on
    length=math.log2(n)
    for l in range(1,length):
        # append products of length l+1
        # I think I know how to do 2 with 2 for loops, and so 3, but I don't know how to do multiple without multiple for loops...
        # as in, how do I write my code to have the number of for loops a thing to consider...
        for smallest_prime in z:
            z=sorted(z)
def Euler71_new(limit,fraction):
    # only need to test near the desired fraction
    best_distance=1
    for d in range(3,limit+1):
        n = math.ceil(d*fraction) - 1
        found = 0
        while found == 0:
            if gcd(n,d) == 1:
                found = 1
            else:
                n += -1
        if fraction-(n/d) < best_distance:
            best_distance=fraction-(n/d)
            N=n
            D=d
    return (N,D)
def Euler96(limit):
    total = 0
    for n in range(1,1+limit//3):
        if n % 2 == 0:
            square=3*(n**2)+8*n+4
            if int(square**0.5)**2 == square:
                total += 3*n+2
        else:
            square=3*(n**2)-2*n-1
            if int(square**0.5)**2 == square:
                total += 3*n+1
    return total
    # this is just wrong, and it's not quite coming . oh? un-oh. so what have i done wrong?
def Euler51_count(p):
    pstr=str(p)
    counts=[]
    for i in range(0,10):
        count=pstr.count(str(i))
        counts.append(count)
    return max(counts)
def Euler51_alternate(limit):
    primes=list_primes(limit)
    result=[]
    for p in primes:
        if Euler51_count(p) > 2:
           result.append(p)
    return result
def Euler51_replace(p,pattern,i):
    # nice, I think this works
    # for a pattern, replaces the corresponding digits in p with i
    # pattern is just a list of numbers
    pstr=str(p)
    for digit in pattern:
        # replace digit^th digit in p with i
        pstr = pstr[:digit] + str(i) + pstr[digit+1:]
    return int(pstr)
def Euler51_pattern_count(p,pattern,primes):
    # pretty sure this works
    # pattern is some subset of len(str(p))
    count = 0
    for i in range(10):
        # i.e. all the digits from 0 to 9
        # replace the missing digits from p with i
        replacement = Euler51_replace(p,pattern,i)
        if replacement in primes:
            count += 1
    return count
def Euler51(n):
    primes=Euler51_alternate(1000000)
    for p in primes:
        # right, that's not what pattern means
        # i have to cycle over lists of length len(str(p))
        # fine, I don't want all permutations, I want all subsets
        l = len(str(p))
        indices=list(range(l))
        for i in range(3,l,3):
            for pattern in combinations(indices,i):
                pattern=list(pattern)
                count = Euler51_pattern_count(p,pattern,primes)
                if count >=n:
                    return p
def Euler54_suits(hand):
    suits=[]
    for card in hand:
        suits.append(list(card)[1])
    return suits
def Euler54_values(hand):
    values=[]
    for card in hand:
        values.append(list(card)[0])
    return values
def Euler54_score(hand):
    # first, find the 'score' of the hand
    # i reckon only a few tie at this stage, and I can do those manually
    flushes = [set(['2','3','4','5','6']),set(['3','4','5','6','7']),set(['4','5','6','7','8']),set(['5','6','7','8','9']),set(['6','7','8','9','T']),set(['7','8','9','T','J']),set(['8','9','T','J','Q']),set(['9','T','J','Q','K']),set(['T','J','Q','K','A'])]
    suits=Euler54_suits(hand)
    values=Euler54_values(hand)
    if len(set(suits)) == 1:
        # this is now correctly identifying flush
        if set(values) in flushes:
            if set(values) == set(['T','J','Q','K','A']):
                return 9
            else:
                return 8
        else:
            return 5
    else:
        if set(values) in flushes:
            return 4
        else:
            valuecounts=[]
            for i in set(values):
                valuecounts.append(values.count(i))
            if max(valuecounts) == 4:
                return 7
            elif max(valuecounts) == 3:
                if set(valuecounts) == set([2,3]):
                    return 6
                else:
                    return 3
            elif max(valuecounts) == 2:
                # we're looking at one or two pairs
                if set(valuecounts) == set([1,2,2]):
                    return 2
                else:
                    return 1
            else:
                return 0
def Euler54_numerise(values):
    newvalues=[]
    orders=[]
    for i in values:
        number=ord(i)
        orders.append(number)
        if number > 47 and number < 58:
            number += -48
        elif number == 84:
            number = 10
        elif number == 74:
            number == 11
        elif number == 81:
            number == 12
        elif number == 75:
            number == 13
        else:
            number == 14
        newvalues.append(number)
    return orders, newvalues
def Euler54_value(hand): 
    values=Euler54_values(hand)
    newvalues=Euler54_numerise(values)
    if Euler54_score(hand) == 0:
        return max(newvalues)
    elif Euler54_score(hand) == 1:
        # find the value of the pair
        # how though? values is a set.
        vector=[0] * 13
        for i in newvalues:
            vector[i] += 1
        return vector
    elif Euler54_score(hand) == 2:
        # find the value of the higher pair
        return 0
    elif Euler54_score(hand) == 3:
        # find the value of the triple
        return 0
    elif Euler54_score(hand) == 4:
        return max(newvalues)
    elif Euler54_score(hand) == 5:
        return max(newvalues)
    elif Euler54_score(hand) == 6:
        # find the value of the triple
        return 0
    elif Euler54_score(hand) == 7:
        # find the value of the four
        return 0
    elif Euler54_score(hand) == 8:
        return max(newvalues)
    else:
        return max(newvalues)  
def Euler54_winner(line):
    cards=line.split()
    hand1=cards[:5]
    hand2=cards[5:]
    value1=Euler54_score(hand1)
    value2=Euler54_score(hand2)
    if value1 > value2:
        return 1
    elif value2 > value1:
        return 2
    else:
        topvalue1=Euler54_value(hand1)
        topvalue2=Euler54_value(hand2)
        if topvalue1 > topvalue2:
            return 1
        elif topvalue2 > topvalue1:
            return 2
        else:
            return 0
    # returns 1 or 2 for the winner, 0 if draw. okay, fine, now I need to handle the ambiguous cases, which is most of them...
    # ah, shit, the rank made up of the higher value wins...
results=[]
lines=[]
with open("0054_poker.txt") as poker:
    for line in poker:
        lines.append(line)
        # results.append(Euler54_winner(line))
def Euler57(limit):
    # where n is the number of things that apppear
    counts = 0
    denom = 2
    for i in range(limit):
        fraction = 1 + Fraction(1,denom)
        num = fraction.numerator
        den = fraction.denominator
        n = len(str(num))
        d = len(str(den))
        if n > d:
            counts += 1
        denom = 2 + Fraction(1,denom)
    return counts
def Euler60_pair(i,j,primes):
    # this function works
    p = int(str(i) + str(j))
    if p in primes:
        return 1
    else:
        return 0
def Euler60_test(list,primes):
    # this function works, although I don't know if it's the setup that I'd like
    for i in list:
        for j in list:
            if j != i:
                # test whether the concatenation works
                if Euler60_pair(i,j,primes) == 1:
                    continue
                else:
                    return 0
    return 1
def Euler60(n):
    # when n=4, should get 792
    # set of five primes, concatenating any pair gives another prime
    # I have no idea how you do smallest sum...I can certainly find _a_ small sum
    return 0
def Euler65(n):
    # looking for the nth convergent of e
    if n == 1:
        e = 2
    elif n % 3 == 0:
        e = (2*n) // 3
    else:
        e = 1
    for i in range(n-1,0,-1):
        if i == 1:
            term = 2
        elif i % 3 == 0:
            term = (2*i)//3
        else:
            term = 1
        e = term + Fraction(1,e)
    return e
def Euler80a(n,d):
    # finds the first d decimal digits of sqrt(n)
    # okay, so it kind of works, but it's very unclear to me and in any case, takes far too long
    # but why does it take so long? like, why does the eighth step take so long?
    base = int(n**0.5)
    result = base
    for i in range(1,d):
        # find the ith digit
        digit = 0
        result = int(str(result)+str(digit))
        maxi = n * (10**(2*i))
        while result**2 < maxi:
            result += 1
        result += -1
    # why is my sum wrong? it's not even off in an interesting way...oh nm
    return sum_of_digits(str(result))
def Euler80(limit):
    # finds the total of the sums of the first 100 digits of the square roots of non-squares less than or equal to limit
    total = 0
    for i in range(1,limit+1):
        if int(i**0.5)**2 != i:
            digitsum=Euler80a(i,100)
            total += digitsum
    return total
def Euler100a(n):
    return (1+(2*n**2-2*n+1)**0.5) / 2
def Euler100b(n):
    result = Euler100a(n)
    if result == int(result):
        return 1
    else:
        return 0
def Euler100c(n,thing):
    # so the candidate should be (1+(2*n**2-2*n+1)**0.5) / 2
    # but the trouble is that this is too big...
    # hm, let's say n/sqrt(2) or even n/1.4
    b = int(n // thing)
    target = n * (n-1)
    while True:
        result = 2*b*(b-1)
        if result > target:
            b += -1
        elif result == target:
            return b
        else:
            return 0
def Euler100(top):
    # find the next one over top
    n = top + 1
    thing=2**0.5
    while True:
        if Euler100c(n,thing) != 0:
            return n, Euler100c(n,thing)
        else:
            n += 1
def Euler68():
    # 10 is on the outside
    # uhh, realising I do not know how to tackle this
    return 0
def Euler93x(A,B,C,D,pattern,operator1,operator2,operator3):
    # this just computes one value - looks like it works so far
    # oh, if 0...how do I just return 0 in that case? i think this works
    if pattern == 0:
        # triple1 w/pair1
        try:
            answer = operator3(operator2(operator1(A,B),C),D)
        except ZeroDivisionError:
            answer = 0
    elif pattern == 1:
        # triple1 w/pair1.5
        try:
            answer = operator3(operator1(A,operator2(B,C)),D)
        except ZeroDivisionError:
            answer = 0
    elif pattern == 2:
        # triple 2 w/pair1.5
        try:
            answer = operator1(A,operator3(operator2(B,C),D))
        except ZeroDivisionError:
            answer = 0
    else:
        # triple2 w/pair2
        try:
            answer = operator1(A,operator2(B,operator3(C,D)))
        except ZeroDivisionError:
            answer = 0
    return answer
def Euler93y(A,B,C,D):
    # looking for the maximum n such that all integers from 1 to n can be made with a,b,c,d
    # i.e. find the set and then look for the smallest that can't be made
    # no, Euler93x should just compute ..., oh
    # no, we'll do it for a given order first, then go over all orderings
    possible = []
    operators=[operator.add,operator.mul,operator.sub,operator.truediv]
    for operator1 in operators:
        for operator2 in operators:
            for operator3 in operators:
                for pattern in range(4):
                    result = Euler93x(A,B,C,D,pattern,operator1,operator2,operator3)
                    if result == int(result):
                        possible.append(int(result))
    return possible
def Euler93z(a,b,c,d):
    # look at all permutations of a,b,c,d into A,B,C,D of Euler93y(A,B,C,D)
    # so far, Euler93y returns a list
    possible = []
    for perm in permutations([a,b,c,d]):
        A=perm[0]
        B=perm[1]
        C=perm[2]
        D=perm[3]
        possible += Euler93y(A,B,C,D)
    possible = set(possible)
    if 1 not in possible:
        answer = 0
    else:
        answer = 1
        while answer in possible:
            answer += 1
        answer += -1
    return answer
def Euler93(limit):
    maxi = 0
    answer = []
    for a in range(1,limit-2):
        for b in range(a+1,limit-1):
            for c in range(b+1,limit):
                for d in range(c+1,limit+1):
                    score = Euler93z(a,b,c,d)
                    # this *should* work so far, so long as Euler93y returns the highest n such that all integers 1 to n can be made with a,b,c,d
                    if score > maxi:
                        maxi = score
                        answer = [a,b,c,d]
    return maxi, answer
def zerotest(a,b):
    try:
        c = a / b
    except ZeroDivisionError:
        c = 0
    return c
def removetest(lst):
    backup = lst
    new = []
    for elt in backup:
        # do not understand why this [:] helps...
        new.append(elt)
        lst.remove(elt)
    return backup, lst, new
def Euler68():
    # right, what are we looking for?
    # start off w/ 10
    # then have the integers 1 to 9 inclusive
    # create the list and draw from it
    avail = [1,2,3,4,5,6,7,8,9]
    neail = avail
    results = []
    for a in neail:
        neail.remove(a)
        for b in neail:
            neail.remove(b)
            score = 10+a+b
            for c in neail:
                neail.remove(c)
                d = score - b - c
                if d in neail:
                    neail.remove(d)
                    for e in neail:
                        neail.remove(e)
                        f = score - d - e
                        if f in neail:
                            neail.remove(f)
                            for g in neail:
                                neail.remove(g)
                                h = score - f - g
                                if h in neail:
                                    neail.remove(h)
                                    i = score - a - h
                                    if i in neail:
                                        vector = [10,a,b,c,d,e,f,g,h,i]
                                        results.append(vector)
        neail = avail
    return results
def permtest():
    lst = []
    for perm in permutations([1,2,3]):
        vector = perm
        lst.append(vector)
    return lst
def Euler68new():
    results = []
    for perm in permutations([1,2,3,4,5,6,7,8,9]):
        a=perm[0]
        b=perm[1]
        c=perm[2]
        d=perm[3]
        e=perm[4]
        f=perm[5]
        g=perm[6]
        h=perm[7]
        i=perm[8]
        score0 = 10 + a + b
        score1 = b + c + d
        score2 = d + e + f
        score3 = f + g + h
        score4 = a + h + i
        if score0 == score1:
            if score1 == score2:
                if score2 == score3:
                    if score3 == score4:
                        vector = perm
                        results.append(vector)
    return results
def contfrac(n):
    # find the continued fraction expansion of sqrt(n)
    # a will be the vector of whatever you call them a_0, a_1, a_2, etc.
    sqrt = n**0.5
    a = [int(sqrt)]
    zerothnum = 1
    zerothb = int(sqrt)
    num = 1
    b = int(sqrt)
    while True:
       DEN = Fraction(num,n-b**2).denominator
       next = int(float(Fraction(1,DEN))*(n**0.5+b))
       a.append(next)
       num = DEN
       b = DEN * a[-1] - b
       if num == zerothnum and b == zerothb:
            # a is correct, but for the purposes of Euler64, we just need the length (well len(a)-1)
            return a
def Euler64(limit):
    total = 0
    for i in range(1,limit+1):
        if int(i**0.5) != i**0.5:
            # based on the assumption that contfrac is returning the length of the continued fraction expansion
            if contfrac(i) % 2 == 1:
                total += 1
    return total
def Euler66cf(D,j):
    # so first, I think we'd like to find the jth convergent - okay, got that, now specifica
    a = contfrac(D)
    h = [a[0],a[1]*a[0]+1]
    k = [1,a[1]]
    if j > 1:
        for i in range(2,j+1):
            base = i % (len(a)-1)
            if base == 0:
                base = len(a) - 1
            h.append(a[base] * h[-1] + h[-2])
            k.append(a[base] * k[-1] + k[-2])
    return h, k
def Euler66alt(D):
    # specifically find the fundamental solution. so choose j appropriately
    a = contfrac(D)
    r = len(a) - 1
    if r % 2 == 0:
        j = r - 1
    else:
        j = 2 * r -1
    h = [a[0],a[1]*a[0]+1]
    k = [1,a[1]]
    if j > 1:
        for i in range(2,j+1):
            base = i % r
            if base == 0:
                base = r
            h.append(a[base] * h[-1] + h[-2])
            k.append(a[base] * k[-1] + k[-2])
    return h[-1]
def Euler66(limit):
    # when limit == 7, should get D = 5
    maxi = 0
    best = 0
    for D in range(2,limit+1):
        if int(D**0.5) != D**0.5:
            # non-square D
            if Euler66alt(D) > maxi:
                # Euler66alt(D) to return x_1 in the fundamental solution (x_1,y_1) of x**2 - D * y**2 = 1
                maxi = Euler66alt(D)
                best = D
    return best
def temp(n):
    one = (3*n+1)*(n-1)
    two = (3*n-1)*(n+1)
    return one, two
def Euler94(limit):
    # let's first sort out the continued fraction expansion of sqrt(3)
    # so it's [1,(1,2)]
    # fundamental solution is 2 / 1
    x = [2]
    l = [1]
    for i in range(limit):
        newx = 2*x[-1]+3*l[-1]
        newl = 2*l[-1]+x[-1]
        x.append(newx)
        l.append(newl)
    # finding ns now
    perimeters = []
    for j in x:
        if j % 3 == 1:
            m = (j - 1) // 3
        else:
            m = (j - 2) // 3
        n = 2 * m + 1
        if j % 3 == 1:
            perimeter = 3 * n + 1
        else:
            perimeter = 3 * n - 1
        perimeters.append(perimeter)
    return perimeters
def Euler61help(s,vector,lst):
    for value2 in lst:
        t = str(value2)
        t = t[:2]
        if s == t:
            vector.append(value2)
    return vector
tri = [ ]
for i in range(45,141):
    tri.append(i*(i+1)//2)
sqr = [ ]
for i in range(32,100):
    sqr.append(i**2)
pen = [ ]
for i in range(26,82):
    pen.append(i*(3*i-1)//2)
hex = [ ]
for i in range(23,71):
    hex.append(i*(2*i-1))
hep = [ ]
for i in range(21,64):
    hep.append(i*(5*i-3)//2)
oct = [ ]
for i in range(19,59):
    oct.append(i*(3*i-2))
def Euler61new():
    # cycle over permutations of tri to hep
    results = []
    for perm in permutations([tri,sqr,pen,hex,hep]):
        vector = []
        for s in perm[0]:
            vector = [s]
            s = str(s)[2:]
            vector = Euler61help(s,vector,perm[1])
            # right...this is off...
            if len(vector) >= 2:
                s = str(vector[-1])[2:]
                vector = Euler61help(s,vector,perm[2])
                if len(vector) >= 3:
                    s = str(vector[-1])[2:]
                    vector = Euler61help(s,vector,perm[3])
                    if len(vector) >= 4:
                        s = str(vector[-1])[2:]
                        vector = Euler61help(s,vector,perm[4])
                        if len(vector) >= 5:
                            s = str(vector[-1])[2:]
                            vector = Euler61help(s,vector,oct)
                            if len(vector) >= 6:
                                last = str(vector[-1])[2:]
                                first = str(vector[0])[:2]
                                if first == last:
                                    results.append(vector)
    return results
def Euler62(n):
    # n is no. of digits, looks for permutations of length at least 2
    # might add a parameter so that we can look for longer permutations
    mini = math.ceil(10**((n-1)/3))
    maxi = int((10**n-1)**(1/3))
    cubes = []
    for x in range(mini,maxi+1):
        cubes.append(x**3)
    # cubes is correct
    results = []
    answers = []
    for value1 in cubes:
        str1 = str(value1)
        for value2 in cubes:
            if value1 != value2:
                str2 = str(value2)
                if sorted(str1) == sorted(str2):
                    if sorted(str1) not in results:
                        results.append(sorted(str1))
                        answers.append(value1)
    # okay, answers is correct now at finding cubes that have at least one other cubic permutation
    # but need to count more. and my computer won't do 13 digits probably, so need a faster way if we get to that point
    # but past now, I can just take...these lists of cubes
    return answers
def Euler62x(n,k):
    poss = Euler62(n)
    # list of cubes with at least one permutation
    # k is the threshold - how many times we're looking for an appearance
    # oh wait, there's a better way
    return 0
def Euler62y(n):
    mini = math.ceil(10**((n-1)/3))
    maxi = int((10**n-1)**(1/3))
    cubes = []
    for x in range(mini,maxi+1):
        cubes.append(x**3)
    cubes2 = []
    for x in cubes:
        # actually, we don't want sorted(str(x)). that's a list, we want it as a string
        y = sorted(str(x))
        z = ''.join(y)
        cubes2.append(z)
    # then, we'd like to count the number of appearances of each element in the list cubes2
    # fine, it's at 12 digits
    return Counter(cubes2)
def Euler62z():
    mini = math.ceil(10**((12-1)/3))
    maxi = int((10**12-1)**(1/3))
    cubes = []
    for x in range(mini,maxi+1):
        cubes.append(x**3)
    cubes2 = []
    for x in cubes:
        y = sorted(str(x))
        z = ''.join(y)
        if z == '012334556789':
            return x
        elif z == '012334566789':
            return x
def Euler70(limit):
    # let's first find those that are permutations?
    # ah, this takes too long, it must be the totient function that takes too long
    lst = []
    best = 100
    for i in range(2,limit):
        j = totient(i)
        if sorted(str(i)) == sorted(str(j)):
            lst.append(i)
    return lst
def Euler70x(limit):
    prim = list_primes(limit // 2)
    semi = []
    k = 0
    l = 0
    p = prim[k]
    q = prim[l]
    while p < limit**0.5:
        while p * q < limit:
            semi.append(p * q)
            l += 1
            if l == len(prim):
                break
            q = prim[l]
        k += 1
        p = prim[k]
        l = k
        q = prim[l]
    semi = sorted(semi)
    return semi
def Euler70y(limit,base):
    prim = list_primes(limit // base)
    answer = 0
    best = 2
    for value in prim:
        if value > base:
            thing = base * value
            totie = (base - 1) * (value - 1)
            if sorted(str(thing)) == sorted(str(totie)):
                if thing / totie < best:
                    best = thing / totie
                    answer = thing
    return best, answer
def Euler70silly():
    newprimes=list_primes(3162)
    top = len(newprimes) - 1
    found = 0
    while found == 0:
        p = newprimes[top]
        if Euler70y(10**7,p)[0] < 1.0007550490432913:
            found = 1
            return p
        else:
            top += -1
def Euler72(n):
    return sum(totient_list(n))-1
def Euler86naive(a,b,c):
    return (a+b)**2+c**2
def Euler86naivf(limit):
    total = 0
    for A in range(1,limit+1):
        for B in range(A,limit+1):
            for C in range(B,limit+1):
                DS = Euler86naive(A,B,C)
                if int(DS**0.5)**2 == DS:
                    total += 1
    return total
def Euler91(limit):
    total = 0
    for x1 in range(limit+1):
        for x2 in range(limit+1):
            # P=(x1,x2)
            d1 = x1**2+x2**2
            for y1 in range(limit+1):
                for y2 in range(limit+1):
                    # Q=[y1,y2]
                    if x1 == y1 and x2 == y2:
                        continue
                    elif x1 == 0 and x2 == 0:
                        continue
                    elif y1 == 0 and y2 == 0:
                        continue
                    else:
                        d2 = y1**2+y2**2
                        d3 = (x1-y1)**2+(x2-y2)**2
                        maxi = max(d1,d2,d3)
                        if maxi == d3:
                            if d1 + d2 == d3:
                                total += 1
                        elif maxi == d2:
                            if d1 + d3 == d2:
                                total +=1
                        else:
                            if d2 + d3 == d1:
                                total += 1
    return total // 2
def Euler95(limit):
    vector = []
    # so vector[i] should be where i goes
    for i in range(limit):
        vector.append(sum_of_factors(i+1) - (i+1))
    return vector
def Euler95new(start):
    lst = [start]
    while True:
        old = lst[-1]
        new = sum_of_factors(old) - old
        if new in lst:
            if new == start:
                return len(lst)
            else:
                return 0
        else:
            lst.append(new)
def Euler95newer(limit):
    best = 0
    for i in range(limit):
        new = Euler95new(i+1)
        if new > best:
            start = i+1
            best = new
    return start, best
def Euler90omg(value,set):
    if value in set:
        return 1
    elif value == 6 and 9 in set:
        return 1
    elif value == 9 and 6 in set:
        return 1
    else:
        return 0
def Euler90help(set1,set2,target):
    # try it 12, then 21
    a=int(target[0])
    b=int(target[1])
    if Euler90omg(a,set1)==1 and Euler90omg(b,set2)==1:
        return 1
    elif Euler90omg(b,set1)==1 and Euler90omg(a,set2)==1:
        return 1
    else:
        return 0
def Euler90helper(set1,set2):
    # pretty sure this code and the two above work
    lst=['01','04','09','16','25','36','49','64','81']
    for target in lst:
        if Euler90help(set1,set2,target) == 0:
            return 0
    return 1
def Euler90():
    total = 0
    for set1 in combinations([0,1,2,3,4,5,6,7,8,9],6):
        for set2 in combinations([0,1,2,3,4,5,6,7,8,9],6):
            if Euler90helper(set1,set2) == 1:
                total += 1
    return total
def Euler60a(d):
    # create matrix (and keep shorter list of primes?) (don't think it's necessary)
        # each should actually be a set
    # d - number of digits
    # speed up by splitting mod 3
    size = 10**d
    primes_list = list_primes(size)
    large_prime = set(list_primes(size**2))
    matrix = [0] * size
    pairs = []
    for p in primes_list:
        p_set = set()
        r = str(p)
        for q in primes_list:
            s = str(q)
            if int(r+s) in large_prime and int(s+r) in large_prime:
                p_set.add(q)
                if {p,q} not in pairs:
                    pairs.append({p,q})
        matrix[p] = p_set
    # it's probably easier at this point to create the list of pairs, rather than a new function
    return matrix, pairs
def Euler60b(cliques,neighbours_matrix):
    # taking list of cliques of size k, create new list of cliques of size k+1
    # doing this enough times will get those of size 5
        # and we start with the pairs
    # cliques should be a list of ... sets. it is, starting with pairs
    new_cliques = []
    for clique in cliques:
        first_prime = min(clique)
        candidates = neighbours_matrix[first_prime]
        for p in clique:
            candidates = candidates & neighbours_matrix[p]
        if len(candidates) != 0:
            for q in list(candidates):
                hold = clique.copy()
                hold.add(q)
                new_cliques.append(hold)
    return new_cliques
def Euler88helper(k,n):
    # determines whether n works for a set of k
    # ...and for my purposes, I can assume that k+2≤n≤2k
    # do you go based off of sum partitions, or based off of...products?
    return 0
def Euler88(k):
    i = 2
    while True:
        if Euler88helper(k,k+i) == 1:
            return k+i
        i += 1
def Euler81converter(matrix):
    # converts to list of diagonals
    size = len(matrix)
    diagonals = [0] * (2 * size - 1)
    for i in range(2 * size - 1):
        vector = []
        for m in range(max(0,i - size + 1),min(i+1,size)):
            row = matrix[m]
            value = row[i-m]
            vector.append(value)
        diagonals[i] = vector
    return diagonals
def Euler81(matrix):
    size = len(matrix) # assuming it's square
    diagonals = Euler81converter(matrix)
    routes = []
    for i in range(2 * size - 1):
        diagonal = diagonals[i]
        if i == 0:
            new_best = diagonal
        elif i < size:
            new_best = []
            previous = routes[-1]
            for j in range(len(diagonal)):
                if j == 0:
                    better_value = diagonal[j] + previous[j]
                elif j == len(diagonal) - 1:
                    better_value = diagonal[j] + previous[j - 1]
                else:
                    better_value = diagonal[j] + min(previous[j],previous[j-1])
                new_best.append(better_value)
        else:
            new_best = []
            previous = routes[-1]
            for j in range(len(diagonal)):
                better_value = diagonal[j] + min(previous[j],previous[j+1])
                new_best.append(better_value)
        routes.append(new_best)
    best = routes[-1]
    best = best[-1]
    return routes
with open("0081_matrix.txt") as f:
    MM = []
    for line in f:
        line = line[:-1]
        line = line.split(',')
        line = list(map(int,line))
        MM.append(line)
#with open("0098_words.txt") as g:
#    anaw = g.read().split(",")
#    anaw = [word[1:-1] for word in anaw]
def Euler98words(word_list):
    lengths = []
    for word in word_list:
        lengths.append(len(word))
    return lengths
def Euler98WL(word_list,length):
    new_list = []
    for word in word_list:
        if len(word) == length:
            new_list.append(word)
    return new_list
def Euler98WA(word_list):
    anagrams = []
    for word0 in word_list:
        for word1 in word_list:
            if word0 != word1:
                if sorted(word0) == sorted(word1):
                    pair = {word0,word1}
                    if pair not in anagrams:
                        anagrams.append(pair)
    return anagrams
#anag = []
# find all square pairs? of a given length?
#for i in range(14,0,-1):
#    temp = Euler98WL(anaw,i)
#    anat = Euler98WA(temp)
#    if len(anat) > 0:
#        anag.append(anat)
def Euler98SQ(length):
    mini = math.ceil((10 ** (length - 1))**.5)
    maxi = int((10 ** length - 1) ** .5)
    squares = []
    for i in range(mini,maxi+1):
        squares.append(i ** 2)
    return squares
def Euler98SQAG(length):
    # no, I don't want this function  
    squares = Euler98SQ(length)
    anagsqus = []
    for square0 in squares:
        for square1 in squares:
            if square0 != square1:
                s0 = str(square0)
                s1 = str(square1)
                if sorted(s0) == sorted(s1):
                    pair = {s0,s1}
                    if pair not in anagsqus:
                        anagsqus.append(pair)
    return anagsqus
def Euler98mapping(word,map):
    # map can be a list of pairs
    word_as_a_list = list(word)
    mapped = ''
    lst = []
    for character in word_as_a_list:
        for place in map:
            if place[0] == character:
                plnum = str(place[1])
                lst.append(plnum)
    answer = ''.join(lst)
    return int(answer)
def Euler98mappin2(word0,word1,map):
    sq0 = Euler98mapping(word0,map)
    sq1 = Euler98mapping(word1,map)
    return sq0,sq1
def Euler98maps(word):
    letters = list(set(list(word)))
    maps = []
    for comb in permutations([0,1,2,3,4,5,6,7,8,9],len(letters)):
        map = []
        for i in range(len(letters)):
            pair = [letters[i],comb[i]]
            map.append(pair)
        maps.append(map)
    return maps
def Euler98pair(word0,word1):
    lst = []
    maps = Euler98maps(word0)
    squares = Euler98SQ(len(word0))
    for map in maps:
        pair = Euler98mappin2(word0,word1,map)
        if pair[0] in squares and pair[1] in squares:
            lst.append(pair)
    return lst
def sqtest(length):
    squares = Euler98SQ(length)
    tru = []
    for square in squares:
        if len(set(list(str(square)))) == length:
            tru.append(square)
    return tru
with open("0082_matrix.txt") as h:
    M2 = []
    for line in h:
        line = line[:-1]
        line = line.split(',')
        line = list(map(int,line))
        M2.append(line)
def matrixtranspose(matrix):
    transpose = [[matrix[j][i] for j in range(len(matrix))] for i in range(len(matrix[0]))]
    return transpose
def vectoraddition(v0,v1):
    addition = []
    for i in range(len(v0)):
        addition.append(v0[i]+v1[i])
    return addition
def Euler82(matrix):
    # use Mtest before seeing the answer for M2
    transpose = matrixtranspose(matrix)
    dimension = len(matrix)
    best_vector = [0] * dimension
    best = [best_vector] * dimension
    best[0] = transpose[0]
    for i in range(1,dimension - 1):
        first_pass = vectoraddition(best[i - 1],transpose[i])
        for j in range(dimension):
            # find the minimal path sum to that point
            best_so_far = first_pass[j]
            for k in range(dimension):
                starting_point = first_pass[k]
                if k < j:
                    test_value = 0
                    for l in range(k+1,j+1):
                        test_value += transpose[i][l]
                    if starting_point + test_value < best_so_far:
                        best_so_far = starting_point + test_value
                elif k > j:
                    test_value = 0
                    for l in range(j,k):
                        test_value += transpose[i][l]
                    if starting_point + test_value < best_so_far:
                        best_so_far = starting_point + test_value
            best[i][j] = best_so_far
    final_column = vectoraddition(transpose[-1],best[-2]) # oh, this is incorrect.
    return min(final_column)
with open("0083_matrix.txt") as matr:
    M3 = []
    for line in matr:
        line = line[:-1]
        line = line.split(',')
        line = list(map(int,line))
        M3.append(line)
v0 = [131,673,234,103,18]
v1 = [201,96,342,965,150]
v2 = [630,803,746,422,111]
v3 = [537,699,497,121,956]
v4 = [805,732,524,37,331]
Mtest = [v0,v1,v2,v3,v4]
with open("0089_roman.txt") as r:
    roman = []
    for line in r:
        line = line[:-1]
        roman.append(line)
def Euler89convert(line):
    # convert any Roman numeral, minimal or not, to an integer
    thousand_sym = 0
    while line[0] == 'M':
        thousand_sym += 1
        if len(line) > 1:
            line = line[1:]
        else:
            line = 'Z'
    
    hundred_sym = 0
    # see what's going on with Cs (Ds and Ms)
    while line[0] == 'D':
        hundred_sym += 5
        if len(line) > 1:
            line = line[1:]
        else:
            line = 'Z'
    while line[0] == 'C':
        hundred_sym += 1
        if len(line) > 1:
            line = line[1:]
        else:
            line = 'Z'
    if line[0] == 'D':
        hundred_sym = 4
        if len(line) > 1:
            line = line[1:]
        else:
            line = 'Z'
    if line[0] == 'M':
        hundred_sym = 9
        if len(line) > 1:
            line = line[1:]
        else:
            line = 'Z'
    
    ten_sym = 0
    # Xs (Ls and Cs)
    while line[0] == 'L':
        ten_sym += 5
        if len(line) > 1:
            line = line[1:]
        else:
            line = 'Z'
    while line[0] == 'X':
        ten_sym += 1
        if len(line) > 1:
            line = line[1:]
        else:
            line = 'Z'
    if line[0] == 'L':
        ten_sym = 4
        if len(line) > 1:
            line = line[1:]
        else:
            line = 'Z'
    if line[0] == 'C':
        ten_sym = 9
        if len(line) > 1:
            line = line[1:]
        else:
            line = 'Z'

    unit_sym = 0
    # Is (V and X)
    while line[0] == 'V':
        unit_sym += 5
        if len(line) > 1:
            line = line[1:]
        else:
            line = 'Z'
    while line[0] == 'I':
        unit_sym += 1
        if len(line) > 1:
            line = line[1:]
        else:
            line = 'Z'
    if line[0] == 'V':
        unit_sym = 4
        if len(line) > 1:
            line = line[1:]
        else:
            line = 'Z'
    if line[0] == 'X':
        unit_sym = 9
        if len(line) > 1:
            line = line[1:]
        else:
            line = 'Z'
    z = thousand_sym * 1000 + hundred_sym * 100 + ten_sym * 10 + unit_sym
    return z
def Euler89sym(d):
    if d == 0:
        return 0
    elif d in [1,5]:
        return 1
    elif d in [2,4,6,9]:
        return 2
    elif d in [3,7]:
        return 3
    else:
        return 4
def Euler89romanise(n):
    # convert integer to length of minimal string of Roman numerals
    thousands = n // 1000
    hundreds = (n - 1000 * thousands) // 100
    tens = (n - 1000 * thousands - 100 * hundreds) // 10
    units = n - 1000 * thousands - 100 * hundreds - 10 * tens
    thousands_sym = thousands
    hundreds_sym = Euler89sym(hundreds)
    tens_sym = Euler89sym(tens)
    units_sym = Euler89sym(units)
    return thousands_sym+hundreds_sym+tens_sym+units_sym
def Euler89helper(line):
    truint = Euler89convert(line)
    trulen = Euler89romanise(truint)
    length = len(line)
    return length - trulen
def Euler89():
    total = 0
    for line in roman:
        total += Euler89helper(line)
    return total
def Euler89test():
    lst = []
    for i in range(1000):
        lst.append(Euler89helper(roman[i]))
    return lst
def Euler84CC(CC_stack,CC,first_place):
    if CC_stack[CC] == 'A':
        return 0
    elif CC_stack[CC] == 'B':
        return 10
    else:
        return first_place
def Euler84CH(CH_stack,CH,first_place,CC_stack,CC):
    if CH_stack[CH] == 'A':
        place = 0
    elif CH_stack[CH] == 'B':
        place = 10
    elif CH_stack[CH] == 'C':
        place = 11
    elif CH_stack[CH] == 'D':
        place = 24
    elif CH_stack[CH] == 'E':
        place = 39
    elif CH_stack[CH] == 'F':
        place = 5
    elif CH_stack[CH] in ['G','H']:
        # next R
        if first_place == 7:
            place = 15
        elif first_place == 22:
            place = 25
        else:
            place = 5
    elif CH_stack[CH] == 'I':
        # next U
        if first_place == 7:
            place = 12
        elif first_place == 22:
            place = 28
        else:
            place = 12
    elif CH_stack[CH] == 'J':
        if first_place != 36:
            place = (first_place - 3) % 40
        else:
            # back to CC
            place = Euler84CC(CC_stack,CC,33)
            CC += 1
    else:
        return first_place, CC, (CH + 1) % 16
    return place, CC, (CH + 1) % 16
def Euler84updator(dice,CC,CH,place,double_counter,CC_stack,CH_stack):
    # state is determined by the dice that you're rolling with, top CC card, top CH card, and your current place
    # this should return the updated top CC card, top CH card, place and dice rolls
    # keep track of prev two dice rolls (somehow noting that triple followed by double is not triple)
    CC_list = [2,17,33]
    CH_list = [7,22,36]
    first_dice = random.randint(1,dice)
    second_dice = random.randint(1,dice)
    if first_dice != second_dice:
        double_counter = 0
    else:
        double_counter += 1
    if double_counter == 3:
        place = 10
        double_counter = 0
    else:
        first_place = place + first_dice + second_dice
        if first_place == 30:
            place = 10
            double_counter = 0
        elif first_place in CC_list:
            place = Euler84CC(CC_stack,CC,first_place)
            CC += 1
            CC = CC % 16
            if place == 10:
                double_counter = 0
        elif first_place in CH_list:
            result = Euler84CH(CH_stack,CH,first_place,CC_stack,CC)
            place = result[0]
            CC = result[1]
            CH = result[2]
            if place == 10:
                double_counter = 0
        else:
            place = first_place
    place = place % 40
    CC = CC % 16
    return CC, CH, place, double_counter
def Euler84simulator(dice,n):
    # dice is number of sides on dice, n is number of dice rolls
    CC_stack = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P']
    CH_stack = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P']
    random.shuffle(CC_stack)
    random.shuffle(CH_stack)
    CC = 0
    CH = 0
    place = 0
    double_counter = 0
    lst = []
    if n == 0:
        return 0
    else:
        for i in range(n):
            new_state = Euler84updator(dice,CC,CH,place,double_counter,CC_stack,CH_stack)
            place = new_state[2]
            CC = new_state[0]
            CH = new_state[1]
            double_counter = new_state[3]
            lst.append(place)
    return lst
# run a game over thousands of goes, track distribution
def Euler84track(dice,n):
    lst = Euler84simulator(dice,n)
    # now need a counting vector of the numbers from 0 to 39 and how many times they appear in the list
    # then translate into distribution by dividing by n
    vector = [0] * 40
    for i in range(40):
        vector[i] = 100 * lst.count(i) / n
    return vector
# run thousands of games, track distribution
def Euler84dist(dice,n,m):
    vector = [0] * 40
    for i in range(m):
        vector = vectoraddition(vector,Euler84track(dice,n))
    for j in range(40):
        vector[j] = vector[j] / m
    return vector
    # okay, so Euler84track above gives an approximate distribution
    # but this is over lots of goes in one game - which is affected by the initial distribution of cards
    # so we should consider different distributions of cards - which is why we do this
def sort_index(lst):
    index = range(len(lst))
    s = sorted(index, reverse=True, key=lambda i: lst[i])
    s = s[:3]
    return s
def Euler84(d,N):
    lst = Euler84dist(d,N,N)
    return sort_index(lst)
# need to define sudokus
# I think we should convert each grid to a list of lists, that makes the most sense to me
with open("0096_sudoku.txt") as sud:
    zero = [line.strip() for line in sud]
        # is 500 lines long  = 50 * 10
    sudokus = []
    for i in range(50):
        vector = []
        for j in range(9):
            # create vector
            ssttrr = zero[10 * i + j + 1]
            vector.append(ssttrr)
        sudokus.append(vector)
def Euler96converter(grid):
    # straightforwardly converts from a list of strings to a list of lists of integers
    lst = []
    for i in range(9):
        vec = []
        lin = grid[i]
        for j in range(9):
            vec.append(int(lin[j]))
        lst.append(vec)
    return lst
def Euler96update(i,j,grid):
    # given a grid and 0 entry (at (i,j)) returns updated entry if possible
        # o/w 0
    row = set(grid[i])
    col = set(grid[k][j] for k in range(9))
    sqr = []
    for k in range(3):
        for l in range(3):
            sqr.append(grid[3 * (i // 3) + k][3 * (j // 3) + l])
    sqr = set(sqr)
    vals = row | col | sqr
    vals.remove(0)
    if len(vals) == 8:
        return 45 - sum(vals)
    else:
        return 0
def Euler96qupdate(i,j,grid):
    # return the row number of j in the ith column (if findable)
    # oh god. so can look - i really don't want to do this problem now...
    found = 0
    if found == 1:
        found = found
    else:
        return 10
def Euler96rupdate(i,j,grid):
    # return the column number of j in the ith row, (if findable)
    found = 0
    if found == 1:
        found = found
    else:
        return 10
def Euler96supdate(i,j,grid):
    # return the ... co-ordinates? of j in the ith square, (if findable)
    found = 0
    if found == 1:
        found = found
    else:
        return 10
def Euler96pass(grid):
    # takes a grid (list of list of integers)
    # returns an updated grid
        # passes through each value, and updates if possible
    for i in range(9):
        vec = grid[i]
        for j in range(9):
            value = vec[j]
            if value == 0:
                grid[i][j] = Euler96update(i,j,grid)
    return grid
def Euler96qass(grid):
    for i in range(9):
        for j in range(1,10):
            # placing j in ith column
            k = Euler96qupdate(i,j,grid)
            if k != 10:
                grid[k][i] = j
    return grid
def Euler96rass(grid):
    for i in range(9):
        vec = grid[i]
        for j in range(1,10):
            # placing j in ith row
            if Euler96rupdate(i,j,grid) != 10:
                found = found
                # update the grid
    return grid
def Euler96sass(grid):
    for i in range(9):
        for j in range(1,10):
            # placing j in ith square
            if Euler96supdate(i,j,grid) != 10:
                found = found
                # update the grid
    return grid
def Euler96three(grid):
    g = Euler96converter(grid)
    # list of lists of integers
    # multiple passes, line by line, to fill in the grid
        # if this doesn't work, then will have to do something else...
    found = 0
    while found == 0:
        g = Euler96pass(g)
        g = Euler96qass(g)
        g = Euler96rass(g)
        g = Euler96sass(g)
        if g[0][0] != 0:
            if g[0][1] != 0:
                if g[0][2] != 0:
                    found = 1
    return int(str(g[0][0])+str(g[0][1])+str(g[0][2]))
def Euler96found(grid,turns):
    g = Euler96converter(grid)
    for i in range(turns):
        g = Euler96pass(g)
        g = Euler96qass(g)
        g = Euler96rass(g)
        g = Euler96sass(g)
    if g[0][0] != 0 and g[0][1] != 0 and g[0][2] != 0:
        return 1
    else:
        return 0
def Euler96():
    total = 0
    for grid in sudokus:
        total += Euler96three(grid)
    return total
def Euler96new(turns):
    founds = []
    for grid in sudokus:
        found = Euler96found(grid,turns)
        founds.append(found)
    return founds

def Euler112updown(char0,char1,dir):
    if dir == 0:
        okay = 1
        if char1 > char0:
            dir = +1
        elif char1 < char0:
            dir = -1
    elif dir == +1:
        if char1 >= char0:
            okay = 1
        else:
            okay = 0
    else:
        # dir = -1
        if char1 <= char0:
            okay = 1
        else:
            okay = 0
    return okay, dir
def Euler112bouncy(n):
    # 1 if bouncy, 0 o/w
    n = [int(char) for char in str(n)]
    z = len(n)
    dir = 0
    for i in range(z-1):
        result = Euler112updown(n[i],n[i+1],dir)
        if result[0] == 0:
            return 1
        else:
            dir = result[1]
    return 0
def Euler112count(n):
    # count number of bouncy up to n
    total = 0
    for i in range(1,n+1):
        total += Euler112bouncy(i)
    return total
def Euler112(percentage):     
    # if 50, 538
    # if 90, 21780
    # want 99
    total = 0
    n = 1
    while True:
        total += Euler112bouncy(n)
        if 100 * total == n * percentage:
            return n
        n += 1
def Euler124list(n):
    prim = list_primes(n)
    lst = [1] * (n + 1)
    for p in prim:
        k = 1
        while k * p <= n:
            lst[k * p] *= p
            k += 1
    lst = lst[1:]
    return lst
def Euler124(k,n):
    lst = Euler124list(n)
    srt = sorted(lst)
    val = srt[k - 1]
    # sorted the first n, then find the kth, have to be careful with indices
    # with srt, can find the kth highest...value of rad(n), but that doesn't automatically tell us n
    return val
def Euler120rem(a,n):
    quotient = a ** 2
    b = 1
    c = 1
    for i in range(n):
        b *= (a - 1)
        b = b % quotient
        c *= (a + 1)
        c = c % quotient
    first = b + c
    return first % quotient
def Euler120rmax(a):
    lst = []
    if a % 2 == 0:
        maxi = a
    else:
        maxi = 2 * a
    for i in range(maxi):
        lst.append(Euler120rem(a,i))
    answer = max(lst)
    return answer
def Euler120():
    tot = 0
    for a in range(3,1001):
        tot += Euler120rmax(a)
    return tot
def Euler108(n):
    # return number of Egyptian fraction pairs for 1/n
    # should be 3 for n = 4, looking for least n such that total > 1000
        # at most 10!
    # pairs x,y - check x in range [n+1,2n]
    tot = 0
    thi = n ** 2
    for x in range(1, n + 1):
        if thi % x == 0:
            tot += 1
    return tot
def Euler108new(limit):
    n = 120120
    while True:
        if Euler108(n) >= limit:
            return n, Euler108(n)
        n += 1
def Euler145check(n):
    if n % 10 == 0:
        return 0
    else:
        rev = int(str(n)[::-1])
        a = str(n + rev)
        for d in range(len(a)):
            if int(a[d]) % 2 == 0:
                return 0
        return 1
def Euler145(limit):
    tot = 0
    for i in range(1,limit+1):
        tot += Euler145check(i)
    return tot
def Euler113help(i):
    # count non-bouncy of length i
    if i == 1:
        return 9
    else:
        const = 9
        incr = 0
        decr = 0
        for j in range(2,min(i + 1, 10)):
            n = binom(9,j)
            # update incr
        for k in range(2,min(i + 1, 11)):
            n = binom(10,k)
            # update decr
        return const+incr+decr
def Euler113guess(i):
    incr = binom(i+8,8)
    decr = binom(i+9,9)
    return incr+decr-10
def Euler113(power):
    tot = 0
    for i in range(1,power+1):
        tot += Euler113guess(i)
    return tot
def Euler119pwrs(power,k):
    lst = []
    # create list of k-digit numbers which are 
    small = math.ceil(10 ** ((k - 1) / power))
    large = int((10 ** k -1) ** (1 / power))
    for i in range(small,large + 1):
        if sum_of_digits(str(i ** power)) == i:
            lst.append(i ** power)
    return lst
def Euler119lst(k):
    # get terms in sequence of k digits
    # power bounds?
    mini = max(math.ceil((k - 1)/(math.log10(9 * k))),2)
    maxi = int(k / math.log10(2))
    lst = []
    for power in range(mini,maxi + 1):
        lst += Euler119pwrs(power,k)
    return lst
def Euler125(limit):
    lst = []
    # sums of squares less than limit
    for i in range(1,int(limit ** 0.5) + 1):
        mus = i**2 + (i + 1) ** 2
        j = i + 1
        while mus < limit:
            lst.append(mus)
            j += 1
            mus += j ** 2
    lst.sort()
    lst = set(lst)
    return lst
def Euler125new(limit):
    tst = Euler125(limit)
    tru = []
    # need to filter on palindromes
    for val in tst:
        if is_palindromic(str(val)) == 1:
            tru.append(val)
    return tru
def Euler104(limit):
    # finds those up to the limit with the first nine digits pandigital
        # oh wait, this ain't right
    a, b = 1, 1
    k = 2
    tru = {'1','2','3','4','5','6','7','8','9'}
    lst = []
    while k <= limit:
        a, b = b, a + b
        s = set(str(b)[:9])
        t = set(str(b)[-9:])
        if s == tru and t == tru:
            lst.append(b)
        k += 1
    return lst
def Euler134help(p,q):
    # ending in p, divisible by q
    l = len(str(p))
    base = 10 ** l
    first = (-p) % q
    #second = (10 ** (q - l - 1)) % q
    second = pow(10,-l,q)
    k = (first * second) % q
    return k * base + p
def Euler134(limit):
    primes = list_primes(limit+100)
    primes.remove(2)
    primes.remove(3)
    length = len(primes)
    tot = 0
    for i in range(length - 1):
        p = primes[i]
        q = primes[i + 1]
        if p < limit:
            tot += Euler134help(p,q)
    return tot
def Euler104new(limit):
    # finds those up to the limit with the last nine digits pandigital
        # oh wait, this ain't right
        # for the first...we'll think of something
    a, b = 1, 1
    k = 2
    base = 10 ** 9
    tru = {'1','2','3','4','5','6','7','8','9'}
    lst = []
    while k <= limit:
        a, b = b, a + b
        a = a % base
        b = b % base
        #s = set(str(b)[:9])
        t = set(str(b)[-9:])
        if t == tru:
            lst.append(b)
            lst.append(k + 1)
        k += 1
    return lst
def Euler104binet(val):
    # find that Fibonacci number
    phi = (1+math.sqrt(5)) / 2
    psi = (1-math.sqrt(5)) / 2
    return round((math.pow(phi,val) - math.pow(psi,val)) / math.sqrt(5))
def Euler104newer(limit):
    lst = Euler104new(limit)
    new = []
    for val in lst:
        comp = Euler104binet(val)
        s = set(str(comp)[:9])
        if s == {'1','2','3','4','5','6','7','8','9'}:
            new.append(val)
    return new
def Euler136help(n):
    # if unique sol., return 1, else 0
    num = 0
    for factor in range(1,int(n**.5)+1):
        if n % factor == 0:
            a = factor
            b = n // factor
            k = (a + b) / 4
            if k == int(k):
                num += 1
    return (num == 1)
def Euler136(limit):
    tot = 0
    for i in range(1,limit):
        if Euler136help(i) == True:
            tot += 1
    return tot
def Euler136new(limit):
    vector = [0] * limit
    for a in range(1,int(limit**.5)+1):
        b = a + 1
        n = a * b
        while n < limit:
            if (a + b) % 4 == 0:
                vector[n] += 1
                b += 4
                n += 4 * a
            else:
                b += 1
                n += a
    return vector.count(1)
def Euler136newer(limit):
    vector = [0] * limit
    for a in range(1, int(limit**0.5) + 1):
        b = a + 1
        n = a * b
        while n < limit:
            if (a + b) % 4 == 0:
                vector[n] += 1
                if b < 3 * a:
                    vector[n] += 1
                b += 4
                n += 4 * a
            else:
                b += 1
                n += a
        # perfect-square case: a == b
        if a % 2 == 0:
            n_sq = a * a
            if n_sq < limit:
                vector[n_sq] += 1
    return vector.count(1)
def Euler187(limit):
    primes = list_primes(limit)
    short = list_primes(int(limit**.5))
    l = len(primes)
    s = len(short)
    tot = 0
    for i in range(s):
        p = primes[i]
        j = i
        q = primes[j]
        while p * q < limit:
            tot += 1
            j += 1
            q = primes[j]
    return tot
#