from inline_markdown import text_to_textnodes
from textnode import TextNode, TextType

# This is the EXACT input from the test
text = "This is **text** with an _italic_ word and a `code block` and an ![image](https://i.imgur.com/zjjcJKZ.png) and a [link](https://boot.dev)"

result = text_to_textnodes(text)

print("Result from text_to_textnodes:")
for i, node in enumerate(result):
    print(f"{i}: {node}")

print("\n\nExpected from test:")
expected = [
    TextNode("This is ", TextType.TEXT),
    TextNode("text", TextType.BOLD),
    TextNode(" with an ", TextType.TEXT),
    TextNode("italic", TextType.ITALIC),
    TextNode(" word and a ", TextType.TEXT),
    TextNode("code block", TextType.CODE),
    TextNode(" and an ", TextType.TEXT),
    TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
    TextNode(" and a ", TextType.TEXT),
    TextNode("link", TextType.LINK, "https://boot.dev"),
]

for i, node in enumerate(expected):
    print(f"{i}: {node}")

print("\n\nAre they equal?", result == expected)
