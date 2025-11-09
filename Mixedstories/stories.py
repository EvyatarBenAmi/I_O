with open("mixed_stories.txt", "r") as f:
    cuonter = 1
    for i in  f: 
        if cuonter % 2 == 0:
            with open("story_A.txt", "a") as f:
                f.write(i)  
                cuonter += 1
        else: 
            with open("story_B.txt", "a") as f:
                f.write(i)  
                cuonter += 1
