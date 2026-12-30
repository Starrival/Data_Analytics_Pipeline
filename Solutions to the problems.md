1. remove duplicates
2. use .strip() on all columns except name and id
3. .str.replace to remove 
	1. h
	2. hrs
	3. %
	4. /100
4. use fillna and fill with median of the columns
5. Limit prev and exam to more than 0 but less than 100


I guess it will be clean then, we will see