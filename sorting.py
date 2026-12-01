#Selection Sort
def selection_sort(nums:list):
    for i in range(len(nums)-1):
        min = i
        for j in range(i,len(nums)):
            if nums[j] < nums[min]: min = j
        nums[i], nums[min] = nums[min], nums[i]
    return nums

#Bubble Sort
def bubble_sort(nums:list):
    for i in range(len(nums)-1, 0, -1):
        for j in range(0,i):
            if nums[j]>nums[j+1]:
                nums[j], nums[j+1] = nums[j+1], nums[j]
    return nums

#Insertion Sort
def insertion_sort(nums:list):
    n = len(nums)
    for i in range(n):
        j = i
        while j>0 and nums[j]<nums[j-1]:
            nums[j], nums[j-1] = nums[j-1], nums[j]
            j-=1
    return nums

# Merge Sort Ascending

def mergeSort(arr, low, high):
    if(low >=high):
        return
    mid = (low+high)//2
    mergeSort(arr,low,mid)
    mergeSort(arr, mid+1,high)
    merge(arr, low, mid, high)

def merge(arr, low, mid, high):

    left = low
    right = mid+1
    temp = []
    while(left<=mid and right<=high):

        if(arr[left]<=arr[right]):
            temp.append(arr[left])
            left+=1
        else:
            temp.append(arr[right])
            right+=1
        
    while(left<=mid):
        temp.append(arr[left])
        left+=1

    while(right<=high):
        temp.append(arr[right])
        right+=1

    for i in range(low,high+1):
        arr[i] = temp[i-low]

# Merge Sort Descending

def mergeSortd(arr, low, high):
    if(low >=high):
        return
    mid = (low+high)//2
    mergeSort(arr,low,mid)
    mergeSort(arr, mid+1,high)
    merge(arr, low, mid, high)

def merge(arr, low, mid, high):

    left = low
    right = mid+1
    temp = []
    while(left<=mid and right<=high):

        if(arr[left]<=arr[right]):
            temp.append(arr[right])
            right+=1
        else:
            temp.append(arr[left])
            left+=1
        
    while(left<=mid):
        temp.append(arr[left])
        left+=1

    while(right<=high):
        temp.append(arr[right])
        right+=1

    for i in range(low,high+1):
        arr[i] = temp[i-low]



        