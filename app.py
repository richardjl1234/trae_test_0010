import streamlit as st
import random
import time
import asyncio
import numpy as np
from typing import List, Callable, Tuple
import plotly.graph_objects as go

st.set_page_config(
    page_title="排序算法可视化",
    page_icon="📊",
    layout="wide"
)

st.title("📊 排序算法可视化")
st.markdown("---")

ALGORITHMS = {
    "冒泡排序": "bubble_sort",
    "选择排序": "selection_sort",
    "插入排序": "insertion_sort",
    "归并排序": "merge_sort",
    "快速排序": "quick_sort",
    "堆排序": "heap_sort"
}

BASE_TIME_BUBBLE = 0.003

TIME_FACTORS = {
    "冒泡排序": 1.0,
    "选择排序": 0.8,
    "插入排序": 0.6,
    "归并排序": 0.15,
    "快速排序": 0.1,
    "堆排序": 0.12
}

MERMAID_DIAGRAMS = {
    "冒泡排序": """
```mermaid
flowchart TD
    A[开始] --> B[遍历数组]
    B --> C{比较相邻元素}
    C -->|前 > 后| D[交换位置]
    C -->|前 <= 后| E[继续]
    D --> E
    E --> F{遍历完成?}
    F -->|否| B
    F -->|是| G[输出有序数组]
    G --> H[结束]
```
""",
    "选择排序": """
```mermaid
flowchart TD
    A[开始] --> B[遍历未排序部分]
    B --> C[找到最小值索引]
    C --> D[与当前位置交换]
    D --> E{遍历完成?}
    E -->|否| B
    E -->|是| F[输出有序数组]
    F --> G[结束]
```
""",
    "插入排序": """
```mermaid
flowchart TD
    A[开始] --> B[从第二个元素开始]
    B --> C[保存当前值]
    C --> D[向前比较]
    D --> E{前元素 > 当前值?}
    E -->|是| F[前元素后移]
    F --> D
    E -->|否| G[插入当前值]
    G --> H{遍历完成?}
    H -->|否| B
    H -->|是| I[输出有序数组]
    I --> J[结束]
```
""",
    "归并排序": """
```mermaid
flowchart TD
    A[开始] --> B{数组长度 > 1?}
    B -->|否| C[返回数组]
    B -->|是| D[分成两半]
    D --> E[递归排序左半]
    D --> F[递归排序右半]
    E --> G[合并两个有序数组]
    F --> G
    G --> H[输出有序数组]
    H --> I[结束]
```
""",
    "快速排序": """
```mermaid
flowchart TD
    A[开始] --> B{数组长度 > 1?}
    B -->|否| C[返回数组]
    B -->|是| D[选择基准元素]
    D --> E[分区: 小左大右]
    E --> F[递归排序左部]
    E --> G[递归排序右部]
    F --> H[合并结果]
    G --> H
    H --> I[输出有序数组]
    I --> J[结束]
```
""",
    "堆排序": """
```mermaid
flowchart TD
    A[开始] --> B[构建最大堆]
    B --> C[取出堆顶元素]
    C --> D[堆尾元素移到堆顶]
    D --> E[调整堆]
    E --> F{堆非空?}
    F -->|是| C
    F -->|否| G[输出有序数组]
    G --> H[结束]
```
"""
}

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

def generate_data(size: int = 5000) -> List[int]:
    return [random.randint(1, 10000) for _ in range(size)]

class SortVisualizer:
    def __init__(self, data: List[int], update_callback: Callable, sleep_time: float = BASE_TIME_BUBBLE):
        self.data = data.copy()
        self.original_data = data.copy()
        self.update_callback = update_callback
        self.sleep_time = sleep_time
        self.comparisons = 0
        self.swaps = 0
        self.highlight_indices = []
        self.pivot_index = -1
        self.sorted_indices = set()
    
    async def update(self, highlights: List[int] = None, pivot: int = -1, sorted_idx: set = None):
        self.comparisons += 1
        if highlights:
            self.highlight_indices = highlights
        self.pivot_index = pivot
        if sorted_idx:
            self.sorted_indices = sorted_idx
        await self.update_callback(self.data, self.highlight_indices, self.pivot_index, self.sorted_indices)
        await asyncio.sleep(self.sleep_time)
    
    async def swap(self, i: int, j: int, highlights: List[int] = None):
        self.data[i], self.data[j] = self.data[j], self.data[i]
        self.swaps += 1
        if highlights:
            self.highlight_indices = highlights
        else:
            self.highlight_indices = [i, j]
        await self.update_callback(self.data, self.highlight_indices, -1, self.sorted_indices)
        await asyncio.sleep(self.sleep_time)
    
    def get_stats(self):
        return {
            "comparisons": self.comparisons,
            "swaps": self.swaps
        }

async def bubble_sort(visualizer: SortVisualizer):
    n = len(visualizer.data)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            await visualizer.update([j, j + 1])
            if visualizer.data[j] > visualizer.data[j + 1]:
                await visualizer.swap(j, j + 1)
                swapped = True
        visualizer.sorted_indices.add(n - i - 1)
        if not swapped:
            for k in range(n - i - 1, -1, -1):
                visualizer.sorted_indices.add(k)
            break

async def selection_sort(visualizer: SortVisualizer):
    n = len(visualizer.data)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            await visualizer.update([j, min_idx])
            if visualizer.data[j] < visualizer.data[min_idx]:
                min_idx = j
        if min_idx != i:
            await visualizer.swap(i, min_idx)
        visualizer.sorted_indices.add(i)

async def insertion_sort(visualizer: SortVisualizer):
    n = len(visualizer.data)
    for i in range(1, n):
        key = visualizer.data[i]
        j = i - 1
        await visualizer.update([i, j])
        while j >= 0 and visualizer.data[j] > key:
            await visualizer.update([j, j + 1])
            visualizer.data[j + 1] = visualizer.data[j]
            visualizer.swaps += 1
            j -= 1
        visualizer.data[j + 1] = key
        visualizer.sorted_indices = set(range(i + 1))
        await visualizer.update([j + 1])

async def merge_sort(visualizer: SortVisualizer):
    async def _merge_sort(left: int, right: int):
        if left < right:
            mid = (left + right) // 2
            await _merge_sort(left, mid)
            await _merge_sort(mid + 1, right)
            await merge(left, mid, right)
    
    async def merge(left: int, mid: int, right: int):
        left_temp = visualizer.data[left:mid + 1]
        right_temp = visualizer.data[mid + 1:right + 1]
        
        i = j = 0
        k = left
        
        while i < len(left_temp) and j < len(right_temp):
            await visualizer.update([k], pivot=mid)
            if left_temp[i] <= right_temp[j]:
                visualizer.data[k] = left_temp[i]
                i += 1
            else:
                visualizer.data[k] = right_temp[j]
                j += 1
            k += 1
            visualizer.swaps += 1
            await visualizer.update([k - 1])
        
        while i < len(left_temp):
            visualizer.data[k] = left_temp[i]
            i += 1
            k += 1
            visualizer.swaps += 1
            await visualizer.update([k - 1])
        
        while j < len(right_temp):
            visualizer.data[k] = right_temp[j]
            j += 1
            k += 1
            visualizer.swaps += 1
            await visualizer.update([k - 1])
    
    await _merge_sort(0, len(visualizer.data) - 1)

async def quick_sort(visualizer: SortVisualizer):
    async def _quick_sort(low: int, high: int):
        if low < high:
            pi = await partition(low, high)
            visualizer.sorted_indices.add(pi)
            await _quick_sort(low, pi - 1)
            await _quick_sort(pi + 1, high)
    
    async def partition(low: int, high: int) -> int:
        pivot = visualizer.data[high]
        i = low - 1
        
        for j in range(low, high):
            await visualizer.update([j, high], pivot=high)
            if visualizer.data[j] <= pivot:
                i += 1
                if i != j:
                    await visualizer.swap(i, j)
        
        if i + 1 != high:
            await visualizer.swap(i + 1, high)
        
        return i + 1
    
    await _quick_sort(0, len(visualizer.data) - 1)
    for i in range(len(visualizer.data)):
        visualizer.sorted_indices.add(i)

async def heap_sort(visualizer: SortVisualizer):
    n = len(visualizer.data)
    
    async def heapify(n: int, i: int):
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2
        
        if l < n:
            await visualizer.update([i, l])
            if visualizer.data[l] > visualizer.data[largest]:
                largest = l
        
        if r < n:
            await visualizer.update([i, r])
            if visualizer.data[r] > visualizer.data[largest]:
                largest = r
        
        if largest != i:
            await visualizer.swap(i, largest)
            await heapify(n, largest)
    
    for i in range(n // 2 - 1, -1, -1):
        await heapify(n, i)
    
    for i in range(n - 1, 0, -1):
        await visualizer.swap(0, i)
        visualizer.sorted_indices.add(i)
        await heapify(i, 0)
    
    visualizer.sorted_indices.add(0)

SORT_FUNCTIONS = {
    "冒泡排序": bubble_sort,
    "选择排序": selection_sort,
    "插入排序": insertion_sort,
    "归并排序": merge_sort,
    "快速排序": quick_sort,
    "堆排序": heap_sort
}

def create_bar_chart(data: List[int], highlights: List[int] = None, 
                      pivot: int = -1, sorted_indices: set = None,
                      title: str = "排序过程可视化") -> go.Figure:
    if not data:
        return go.Figure()
    
    x = list(range(len(data)))
    colors = []
    
    if sorted_indices is None:
        sorted_indices = set()
    
    for i in range(len(data)):
        if i in sorted_indices:
            colors.append('rgb(46, 204, 113)')
        elif i == pivot:
            colors.append('rgb(255, 165, 0)')
        elif highlights and i in highlights:
            colors.append('rgb(231, 76, 60)')
        else:
            colors.append('rgb(52, 152, 219)')
    
    fig = go.Figure(data=[
        go.Bar(
            x=x,
            y=data,
            marker_color=colors,
            text=[f"{val}" for val in data],
            textposition='auto',
        )
    ])
    
    fig.update_layout(
        title={
            'text': title,
            'y': 0.95,
            'x': 0.5,
            'xanchor': 'center',
            'yanchor': 'top'
        },
        xaxis_title="索引",
        yaxis_title="数值",
        showlegend=False,
        height=400,
        margin=dict(l=20, r=20, t=50, b=20)
    )
    
    fig.update_xaxes(showticklabels=False)
    
    return fig

def main():
    if 'data' not in st.session_state:
        st.session_state.data = generate_data(5000)
    
    if 'is_sorting' not in st.session_state:
        st.session_state.is_sorting = False
    
    if 'sorted_data' not in st.session_state:
        st.session_state.sorted_data = None
    
    if 'sort_stats' not in st.session_state:
        st.session_state.sort_stats = None
    
    if 'sort_time' not in st.session_state:
        st.session_state.sort_time = None
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("### 🎛️ 控制面板")
        
        selected_algorithm = st.selectbox(
            "选择排序算法",
            list(ALGORITHMS.keys()),
            index=0,
            key='algorithm_selector'
        )
        
        data_size = st.slider(
            "数据量",
            min_value=100,
            max_value=10000,
            value=5000,
            step=100,
            key='data_size'
        )
        
        speed = st.slider(
            "可视化速度",
            min_value=0.1,
            max_value=5.0,
            value=1.0,
            step=0.1,
            key='speed_factor',
            help="1.0 为基准速度，数值越大越快"
        )
        
        col_regen, col_sort = st.columns(2)
        
        with col_regen:
            if st.button("🔄 重新生成数据", use_container_width=True, disabled=st.session_state.is_sorting):
                st.session_state.data = generate_data(data_size)
                st.session_state.sorted_data = None
                st.session_state.sort_stats = None
                st.session_state.sort_time = None
                st.rerun()
        
        with col_sort:
            sort_button = st.button(
                "▶️ 开始排序",
                use_container_width=True,
                type='primary',
                disabled=st.session_state.is_sorting
            )
        
        st.markdown("---")
        
        if st.session_state.sort_stats:
            st.markdown("### 📊 排序统计")
            stats = st.session_state.sort_stats
            st.metric("比较次数", f"{stats['comparisons']:,}")
            st.metric("交换次数", f"{stats['swaps']:,}")
            if st.session_state.sort_time:
                st.metric("耗时", f"{st.session_state.sort_time:.2f} 秒")
        
        st.markdown("---")
        st.markdown("### 📖 算法说明")
        st.markdown(ALGORITHM_DESCRIPTIONS[selected_algorithm])
    
    with col2:
        st.markdown("### 📈 算法流程图")
        st.markdown(MERMAID_DIAGRAMS[selected_algorithm])
        
        st.markdown("---")
        st.markdown("### 🎨 排序过程可视化")
        
        chart_placeholder = st.empty()
        
        status_placeholder = st.empty()
        
        if not st.session_state.is_sorting:
            if st.session_state.sorted_data is not None:
                fig = create_bar_chart(
                    st.session_state.sorted_data,
                    sorted_indices=set(range(len(st.session_state.sorted_data))),
                    title="排序完成！"
                )
                chart_placeholder.plotly_chart(fig, use_container_width=True)
                status_placeholder.success("✅ 排序已完成！")
            else:
                fig = create_bar_chart(
                    st.session_state.data[:100],
                    title="原始数据（显示前100个元素）"
                )
                chart_placeholder.plotly_chart(fig, use_container_width=True)
                status_placeholder.info("ℹ️ 点击\"开始排序\"按钮开始可视化")
    
    if sort_button:
        st.session_state.is_sorting = True
        
        async def run_sorting():
            data = st.session_state.data.copy()
            factor = TIME_FACTORS[selected_algorithm] / speed
            sleep_time = BASE_TIME_BUBBLE * factor
            
            sort_func = SORT_FUNCTIONS[selected_algorithm]
            
            chart_placeholder = st.empty()
            status_placeholder = st.empty()
            
            async def update_chart(data, highlights, pivot, sorted_indices):
                display_data = data[:100]
                display_highlights = [h for h in (highlights or []) if h < 100]
                display_pivot = pivot if pivot < 100 else -1
                display_sorted = {s for s in sorted_indices if s < 100}
                
                fig = create_bar_chart(
                    display_data,
                    highlights=display_highlights,
                    pivot=display_pivot,
                    sorted_indices=display_sorted,
                    title=f"{selected_algorithm} - 排序中... (比较: {visualizer.comparisons}, 交换: {visualizer.swaps})"
                )
                chart_placeholder.plotly_chart(fig, use_container_width=True)
            
            visualizer = SortVisualizer(data, update_chart, sleep_time)
            
            status_placeholder.warning(f"⏳ 正在执行 {selected_algorithm}...")
            
            start_time = time.time()
            
            await sort_func(visualizer)
            
            end_time = time.time()
            
            st.session_state.sorted_data = visualizer.data
            st.session_state.sort_stats = visualizer.get_stats()
            st.session_state.sort_time = end_time - start_time
            st.session_state.is_sorting = False
            
            st.rerun()
        
        asyncio.run(run_sorting())

if __name__ == "__main__":
    main()
