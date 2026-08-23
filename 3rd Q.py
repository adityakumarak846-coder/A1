def Max_out_of_three(A, B, C):
    if A == B == C:
        print(-1)
    elif A >= B and A >= C:
        print(A)
    elif B >= A and B >= C:
        print(B)
    else:
        print(C)
