# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        len1=0
        len2=0
        tab1=[]
        tab2 = []
        temp = l1
        while temp != None:
            tab1.append(temp.val)
            len1 +=1
            temp=temp.next
        
        temp=l2
        while temp != None:
            tab2.append(temp.val)
            len2 +=1
            temp=temp.next
        
        print(len1)
        print(len2)
        print(tab1)
        print(tab2)

        num1 =tab1[0]
        num2 =tab2[0]
        for i in range(1,len1):
            num1 += int(tab1[i])*10**i
        for i in range(1,len2):
            num2 += int(tab2[i])*10**i


        print(num1)
        print(num2)
        res = num1+num2

        res_rew = [int(d) for d in str(res)][::-1]

        dummy = ListNode()
        current = dummy
        for i in res_rew:
            current.next = ListNode(int(i))
            current= current.next

        return dummy.next
            


       
        

        