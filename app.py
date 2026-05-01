import streamlit as st
import os

st.set_page_config(
    page_title="排序算法可视化",
    page_icon="📊",
    layout="wide"
)

ALGORITHMS = [
    "冒泡排序",
    "选择排序", 
    "插入排序",
    "归并排序",
    "快速排序",
    "堆排序"
]

ALGORITHM_DESCRIPTIONS = {
    "冒泡排序": """
**算法简介：**
冒泡排序是一种简单的排序算法，它重复地遍历要排序的数组，比较相邻元素，如果它们的顺序错误就把它们交换过来。

**时间复杂度：**
- 平均：O(n²)
- 最坏：O(n²)
- 最好：O(n)

**空间复杂度：** O(1)
**稳定性：** 稳定
""",
    "选择排序": """
**算法简介：**
选择排序每次从未排序部分选择最小（或最大）的元素，将其放到已排序部分的末尾。

**时间复杂度：**
- 平均：O(n²)
- 最坏：O(n²)
- 最好：O(n²)

**空间复杂度：** O(1)
**稳定性：** 不稳定
""",
    "插入排序": """
**算法简介：**
插入排序通过构建有序序列，对于未排序数据，在已排序序列中从后向前扫描，找到相应位置并插入。

**时间复杂度：**
- 平均：O(n²)
- 最坏：O(n²)
- 最好：O(n)

**空间复杂度：** O(1)
**稳定性：** 稳定
""",
    "归并排序": """
**算法简介：**
归并排序采用分治法（Divide and Conquer），将数组分成两半，递归排序后合并。

**时间复杂度：**
- 平均：O(n log n)
- 最坏：O(n log n)
- 最好：O(n log n)

**空间复杂度：** O(n)
**稳定性：** 稳定
""",
    "快速排序": """
**算法简介：**
快速排序选择一个基准元素，将数组分成两部分，一部分都比基准小，另一部分都比基准大，然后递归排序。

**时间复杂度：**
- 平均：O(n log n)
- 最坏：O(n²)
- 最好：O(n log n)

**空间复杂度：** O(log n)
**稳定性：** 不稳定
""",
    "堆排序": """
**算法简介：**
堆排序利用堆这种数据结构，先构建最大堆，然后反复取出堆顶元素并调整堆。

**时间复杂度：**
- 平均：O(n log n)
- 最坏：O(n log n)
- 最好：O(n log n)

**空间复杂度：** O(1)
**稳定性：** 不稳定
"""
}

def get_html_template():
    """获取HTML模板内容"""
    template_path = os.path.join(os.path.dirname(__file__), 'templates', 'sort_visualizer.html')
    try:
        with open(template_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return ""

def main():
    st.title("📊 排序算法可视化")
    st.markdown("---")
    
    if 'selected_algorithm' not in st.session_state:
        st.session_state.selected_algorithm = "冒泡排序"
    
    col1, col2 = st.columns([1, 3])
    
    with col1:
        st.markdown("### 🎛️ 控制面板")
        
        selected_algorithm = st.selectbox(
            "选择排序算法",
            ALGORITHMS,
            index=ALGORITHMS.index(st.session_state.selected_algorithm),
            key='algorithm_selector'
        )
        
        if selected_algorithm != st.session_state.selected_algorithm:
            st.session_state.selected_algorithm = selected_algorithm
            st.rerun()
        
        st.markdown("---")
        st.markdown("### 📖 算法说明")
        st.markdown(ALGORITHM_DESCRIPTIONS[selected_algorithm])
    
    with col2:
        html_content = get_html_template()
        
        if html_content:
            js_algorithm_switch = f"""
            <script>
            document.addEventListener('DOMContentLoaded', function() {{
                setTimeout(function() {{
                    if (window.currentAlgorithm !== "{selected_algorithm}") {{
                        window.currentAlgorithm = "{selected_algorithm}";
                        window.updateMermaid("{selected_algorithm}");
                    }}
                }}, 100);
            }});
            </script>
            """
            
            html_with_algorithm = html_content.replace(
                '</body>',
                js_algorithm_switch + '</body>'
            )
            
            st.components.v1.html(
                html_with_algorithm,
                height=800,
                scrolling=True
            )
        else:
            st.error("无法加载HTML模板文件，请检查 templates/sort_visualizer.html 是否存在")
    
    st.markdown("---")
    st.markdown("""
    ### 💡 使用说明
    1. **选择算法**：从左侧下拉菜单中选择要可视化的排序算法，上方会显示对应的Mermaid流程图
    2. **调整参数**：可以调整数据量（100-10000）和可视化速度（0.1x - 5x）
    3. **重新生成**：点击"重新生成数据"按钮获取新的随机数组
    4. **开始排序**：点击"开始排序"按钮开始可视化过程
    5. **停止排序**：点击"停止"按钮可以随时停止排序过程
    
    ### 🎨 颜色说明
    - 🔵 **蓝色**：普通数据
    - 🔴 **红色**：正在比较的元素
    - 🟠 **橙色**：基准/枢轴元素  
    - 🟢 **绿色**：已排序元素
    """)

if __name__ == "__main__":
    main()
