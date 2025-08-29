class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        
        new = nums1 + nums2
        new.sort()
        if len(new)%2 ==0:
            med = float((new[int(len(new)//2)]+new[int((len(new)-1)//2)]))/2
        else:
            med = new[(len(new)-1)/2]

        return med
        