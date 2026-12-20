courses = ['Python', 'Java', 'C++', 'JavaScript']
#print(courses[0])  # Output: Python
#print(courses[1])  # Output: Java
#print(courses[2])  # Output: C++
#print(courses[3])  # Output: JavaScript
#print(courses[-1])  # Output: JavaScript
#print(courses[-2])  # Output: C++
#print(courses[-3])  # Output: Java
#print(courses[-4])  # Output: Python
courses_2 = ['Ruby', 'Go', 'Swift']
#print(courses[1:3])  # Output: ['Java', 'C++']
courses.insert(2, 'Ruby')
#print(courses)  # Output: ['Python', 'Java', 'Ruby', 'C++', 'JavaScript']
#courses.append(courses_2)
#print(courses)  # Output: ['Python', 'Java', 'Ruby', 'C++', 'JavaScript', ['Ruby', 'Go', 'Swift']] 
#courses.extend(courses_2)
#print(courses)  # Output: ['Python', 'Java', 'Ruby', 'C++', 'JavaScript', ['Ruby', 'Go', 'Swift'], 'Ruby', 'Go', 'Swift']
courses.pop(2)
#print(courses)  # Output: ['Python', 'Java', 'C++', 'JavaScript', ['Ruby', 'Go', 'Swift'], 'Ruby', 'Go', 'Swift']
#courses.sort() 
sorted_courses = sorted(courses)
courses.sort(reverse=True)
print(sorted_courses)  # Output: ['C++', 'Go', 'Java', 'JavaScript', 'Python', 'Ruby', ['Ruby', 'Go', 'Swift']] 
print(courses)  # Output: ['C++', 'Java', 'JavaScript', 'Python', ['Ruby', 'Go', 'Swift'], 'Ruby', 'Go', 'Swift']
print('Python' in courses)  # Output: True   


numbers = [5, 2, 9, 1, 5, 6]
numbers.sort()
print(max(numbers))  # Output: 9
print(min(numbers))  # Output: 1

#tuples are immutable

tuple_courses = ('Python', 'Java', 'C++', 'JavaScript')

print(tuple_courses[0])  # Output: Python
print(tuple_courses)  # Output: ('Python', 'Java', 'C++', 'JavaScript')

#sets are unordered collections of unique elements

cs_courses = {'Python', 'Java', 'C++', 'JavaScript'}
print(cs_courses)  # Output: {'Python', 'Java', 'C++', 'JavaScript'}
art_courses = {'Painting', 'Sculpture', 'Photography'}
all_courses = cs_courses.union(art_courses)
print(all_courses)  # Output: {'Python', 'Java', 'C++', 'JavaScript', 'Painting', 'Sculpture', 'Photography'} 
