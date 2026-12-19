class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        def dfs(i,j,r,c,initial,visi):
            if i<0 or i>=r or j<0 or j>=c:
                return 
            if visi[i][j] !=initial:
                return 

            if visi[i][j]==color:
                return 
            visi[i][j]=color    

            dfs(i+1,j,r,c,initial,visi) 
            dfs(i-1,j,r,c,initial,visi) 
            dfs(i,j+1,r,c,initial,visi)
            dfs(i,j-1,r,c,initial,visi)           

        if image[sr][sc]==color :
            return image
        r=len(image)
        c=len(image[0])
        initial=image[sr][sc] 
        visi=deepcopy(image)  
        dfs(sr,sc,r,c,initial,visi) 
        return visi    
                  
                  
        