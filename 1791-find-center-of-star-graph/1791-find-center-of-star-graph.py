class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        if len(edges)<2:
            return
        edge=edges[0]
        remain=[]
        for i in range(1,len(edge)):
            nextedge=edges[i]
            for val in edge:
                if val in nextedge:
                    remain.append(val)
            edge=remain
            remain=[]
        if len(edge)==0 or len(edge)>1:
            return 
        else:
            return edge[0]
            
