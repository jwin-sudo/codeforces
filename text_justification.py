'''
use dictionary to calculate word : len(word)
loop through each word 
    while length < max_width 
         res += word + ""
    
    if total_width < max_width:
        calculate the gaps and how many words there are 
         
        calculate how many words there are 
             len(res) - 1 
             #spacing 
             left_over = max_width - space_occupied 
             if left_over is even:
                left_over // 2 
             else:
                single_space = left_over % 2 
                

Time: O(n) + O(L * W)
Auxiliary space: O(W), exclusing the output
n = number of words, L = number of output lines, W = maxWidth

xample 1:
Input: words = ["This","is","an","example","of","text","justification."], maxWidth = 16
Output:

This :4 
is :2
an :2
example :7

This  is  an
example

[
 "This    is    an",
 "example  of text",
 "justification.  "
]
'''

from typing import List 

def text_justification(words: List[str], maxWidth):
    res = []
    n = len(words)
    idx = 0 

    while idx < n:
        line_len = len(words[idx]) 
        last = idx + 1 

        while last < n and  line_len + 1 + len(words[last]) <= maxWidth:
            line_len += 1 + len(words[last])
            last += 1 

        num_words = last - idx 
        is_last_line = (last ==n)
        line_parts = []

        if num_words == 1 or is_last_line:
            text = " ".join(words[idx:last])
            line_parts.append(text)
            line_parts.append(" " * (maxWidth - len(text)))
        
        else:
            raw_char_len = line_len - (num_words - 1)
            total_spaces = maxWidth - raw_char_len
            gaps = num_words - 1 

            base = total_spaces // gaps 
            extra = total_spaces % gaps 

            for i in range(idx, last - 1):
                line_parts.append(words[i])
                spaces = base + (1 if extra > 0 else 0)
                line_parts.append(" " * spaces)
                if extra > 0:
                    extra -= 1 
            
            line_parts.append(words[last-1])

        res.append("".join(line_parts))
        idx = last 
    return res 

words = ["This","is","an","example","of","text","justification."]
maxWidth = 16
print(text_justification(words, maxWidth))
