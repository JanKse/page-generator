# UML CLASS DIAGRAM

```mermaid
classDiagram
	Page "1..*" --o "1" PageManager
	XmlFile <|-- Page
	XmlFile <|-- Layout
	XmlFile <|-- Content
	XmlFile <|-- DataBinding
	XmlFile <|-- EventBinding
	XmlFile <|-- TmxFile
	Page --> "1" Layout
	Content --> "1" DataBinding
	Content --> "1" EventBinding
	Content --> "1" TmxFile
	LayoutArea "1..*" --o "1" Layout
	
	class PageManager{
		+list[Page] pageList
		+VisFile visFile
		+createPages()
		+getProjectVisu()$
		+getProjectLayouts()$
		+visuFileWatcher()
	}
	class Page{
		+str id
		+Layout layout
		+str visuId
		+list[Content]
		+list[Area] areaList
		+createPageDir()
		+getLayoutById()
		+createXmlTree()
	}
	
	class Content{
		+str id
		+int height
		+int width
		+Databinding dataBinding
		+EventBinding eventBinding
		+TmxFile tmxFile
		+createXmlTree()
	}
	
	class DataBinding{
		+str id
		+createXmlTree()
	}
	
	class EventBinding{
		+str id
		+createXmlTree()
	}
	
	class TmxFile{
		+str nameSpace
		+createXmlTree()
	}
	
	class XmlFile{
		+str fileName
		+Path filePath
		+Path dirName
		+any xmlTree
		+saveFile()
		+loadXmlFile()
	
	}
	
	class Layout{
		+str id
		+int height
		+int width
		+list[LayoutArea] areaList
		+getAreaIndexByName()
		+objectify()
	}
	
	class LayoutArea{
		+str id
		+int height
		+int width
		
	}
```