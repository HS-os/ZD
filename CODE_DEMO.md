# 店铺陈列AI评价系统 - 演示文档

## 如何展示代码

### 方式1：直接查看源文件

1. 打开文件夹：
   ```
   C:\Users\CH\.openclaw\workspace\store-display-ai-v2\
   ```

2. 右键 `index-standalone.html` → "打开方式" → 选择任意文本编辑器（记事本、VS Code等）

3. 可以看到完整的代码结构：
   - HTML结构（第1-80行左右）
   - CSS样式
   - Vue.js应用逻辑
   - 本地AI引擎（第220-380行左右）

---

### 方式2：VS Code演示（推荐）

1. 下载 VS Code：https://code.visualstudio.com/
2. 用 VS Code 打开 `index-standalone.html`
3. 可以展示：
   - 代码高亮
   - 目录结构
   - 函数跳转

---

### 方式3：命令行展示核心代码

```bash
# 查看代码行数
wc -l index-standalone.html

# 查看核心AI模块
grep -n "extractImageFeatures\|analyzeDisplayImage\|analyzeAppearanceImage" index-standalone.html
```

---

## 代码结构说明

```
index-standalone.html (约28KB, 600+行)

├── <head> 外部依赖
│   ├── Vue 3 (CDN)
│   ├── Vuetify 3 (CDN)
│   └── MDI Icons
│
├── <style> 样式定义
│   ├── 布局样式
│   ├── 组件样式
│   └── 响应式
│
├── <body> HTML结构
│   ├── 登录页面
│   ├── 上传区域（两张图片）
│   ├── 结果展示
│   └── 历史记录
│
└── <script> JavaScript逻辑
    ├── LocalAIEngine (本地AI分析引擎)
    │   ├── analyze() - 主分析函数
    │   ├── analyzeDisplayImage() - 陈列效果分析
    │   ├── analyzeAppearanceImage() - 店容店貌分析
    │   └── extractImageFeatures() - 图像特征提取
    │
    ├── Vue应用
    │   ├── 状态管理
    │   ├── 用户认证
    │   ├── 图片处理
    │   └── 数据存储
    │
    └── 辅助函数
```

---

## 关键代码片段展示

### 1. 图像特征提取（核心算法）

```javascript
async extractImageFeatures(file) {
  const img = new Image();
  const canvas = document.createElement('canvas');
  const ctx = canvas.getContext('2d');
  
  // 1. 读取图片像素
  canvas.width = 120;
  canvas.height = 120;
  ctx.drawImage(img, 0, 0, 120, 120);
  const imageData = ctx.getImageData(0, 0, 120, 120);
  
  // 2. 提取特征
  // - 亮度 (brightness)
  // - 对比度 (contrast)  
  // - 色彩方差 (colorVariance)
  // - 边缘密度 (edgeDensity)
  // - 规则边缘比例 (regularEdgeRatio)
  
  // 3. 返回特征向量
  return { brightness, contrast, colorVariance, edgeDensity, ... };
}
```

### 2. 陈列效果评分逻辑

```javascript
async analyzeDisplayImage(file) {
  const features = await this.extractImageFeatures(file);
  
  // 判断是否为"简单堆砌"
  const isSimplePile = 
    (features.edgeDensity > 0.15 && features.contrast < 0.3) ||
    (features.edgeDensity > 0.25);
  
  // 判断是否有创意设计
  const hasCreativeDisplay = 
    features.contrast > 0.35 && 
    features.regularEdgeRatio > 0.1 &&
    features.colorVariance > 70;
  
  // 评分
  if (isSimplePile && !hasCreativeDisplay) {
    return { rating: '一般', ... };
  } else if (hasCreativeDisplay) {
    return { rating: '好', ... };
  } else {
    return { rating: '较好', ... };
  }
}
```

---

## 演示要点

1. **纯前端实现**：无需后端服务器，直接浏览器运行
2. **本地AI**：不调用外部API，隐私安全
3. **图像处理**：Canvas API读取像素，实时分析
4. **评分规则**：基于图像特征匹配业务标准

---

## 下一步扩展

如需更准确的AI分析，可以：

1. **接入视觉大模型**：MiniMax/Claude/GPT-4V
2. **增加训练数据**：收集更多样本优化规则
3. **云端部署**：Vercel + Supabase
4. **移动端小程序**：uni-app跨平台