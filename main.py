
class node:
    def __init__(self,data):
        self.left = None
        self.data = data
        self.right = None
        self.bf = 0
        self.height = 0


inp = [45,25,48,96,12,48,8,1,2,5,7]

max_len = 7

hash_list = [None for i in range(max_len)]


def compute_height(root):
    l_height = 0
    r_height = 0
   
    if root.left == None and root.right == None:
        root.height = 0
        root.bf = 0
    else:
        if root.left!=None:
            compute_height(root.left)
            l_height = root.left.height + 1
        if root.right!=None:
            compute_height(root.right)
            r_height = root.right.height + 1
           
        root.height = max(l_height,r_height)
        root.bf = l_height - r_height
   

def avl_rotation(root,main_root,prev):
    if root == None:
        return
    else:
       
        if abs(root.bf) == 2:
           
            print("Found a balancing violation")
           
            if root.left!=None and abs(root.left.bf)==2:
                return avl_rotation(root.left,main_root,root)
               
            if root.right!=None and abs(root.right.bf)==2:
                return avl_rotation(root.right,main_root,root)
               
            else:
               
                if root.left != None and abs(root.left.height)==root.height-1 and root.left.left!=None and abs(root.left.left.height)==root.height-2:
                    if root == main_root:
                        print("violation at root")
                        main_root = root.left
                        if main_root.right!=None:
                            root.left = main_root.right
                            main_root.right = root
                        else:
                            root.left = None
                            main_root.right = root
                    else:
                        prev.left = root.left
                        if prev.left.right!=None:
                            root.left = prev.left.right
                            prev.left.right = root
                        else:
                            root.left = None
                            prev.left.right = root
                       
                    print("Left Left violation")
                    return main_root
                   
                if root.left != None and abs(root.left.height)==root.height-1 and root.left.right!=None and abs(root.left.right.height)==root.height-2:
                    if root == main_root:
                        print("violation at root")
                        main_root = root.left.right
                        temp = root.left
                        root.left = main_root.right
                        main_root.right = root
                        temp.right = main_root.left
                        main_root.left = temp
                    else:
                        prev.left = root.left.right
                        temp = root.left
                        root.left = prev.left.right
                        prev.left.right = root
                        temp.right = prev.left.left
                        prev.left.left = temp
                       
                       
                    print("Left Right violation")
                    return main_root
                   
                if root.right != None and abs(root.right.height)==root.height-1 and root.right.left!=None and abs(root.right.left.height)==root.height-2:
                    if root == main_root:
                        print("violation at root")
                        main_root = root.right.left
                       
                        if root.right.left.right != None:
                            temp = root.right.left.right
                            root.right.left.right = root.right
                            root.right.left = temp
                        else:
                            root.right.left.right = root.right
                            root.right.left = None
                       
                        if main_root.left != None:
                            temp = main_root.left
                            main_root.left = root
                            root.right = temp
                        else:
                            main_root.left = root
                            root.right = None
                           
                    else:
                        prev.right = root.right.left
                        if root.right.left.right != None:
                            temp = root.right.left.right
                            root.right.left.right = root.right
                            root.right.left = temp
                        else:
                            root.right.left.right = root.right
                            root.right.left = None
                           
                        if prev.right.left != None:
                            temp = prev.right.left
                            prev.right.left = root
                            root.right = temp
                        else:
                            prev.right.left = root
                            root.right = None
                       
                       
                    print("Right Left violation")
                    return main_root
                   
                if root.right != None and abs(root.right.height)==root.height-1 and root.right.right!=None and abs(root.right.right.height)==root.height-2:
                    if root == main_root:
                        print("violation at root")
                        main_root = root.right
                        if root.right.left!=None:
                            temp = root.right.left
                            root.right.left = root
                            root.right = temp
                        else:
                            root.right.left = root
                            root.right = None
                    else:
                        prev.right = root.right
                        if root.right.left!=None:
                            temp = root.right.left
                            root.right.left = root
                            root.right = temp
                        else:
                            root.right.left = root
                            root.right = None
                    print("Right Right violation")
                    return main_root
        else:
            return main_root
   
def insert(root,data):
    if root == None:
        root = node(data)
        return root
    else:
       
        if data<root.data:
            if root.left==None:
                root.left = node(data)
            else:
                insert(root.left,data)
        else:
            if root.right==None:
                root.right = node(data)
            else:
                insert(root.right,data)
               
        l_height = 0
        r_height = 0
        if root.left != None:
            l_height = root.left.height + 1
        if root.right !=None:
            r_height = root.right.height + 1
           
        root.height = max(l_height,r_height)
        root.bf = l_height - r_height
               
def preorder(root):
    if root != None:
        print(root.data,root.height,root.bf)
        if root.left!=None:
            preorder(root.left)
        if root.right!=None:
            preorder(root.right)
    else:
        return None

        
for i in inp:
    index = i%max_len
    if hash_list[index] == None:
        hash_list[index] = node(i)
    else:
        print("collision occured for",i)  
        root = hash_list[index]
        insert(root,i)
        root = avl_rotation(root,root,None)
        compute_height(root)
        

print("Final Hash list:")
for i in hash_list:
    print(i.data,end = " ")
    
    
    
    
    
