# Konfiguračný súbor
``` xml
<?xml version="1.0" encoding="utf-8"?>
<configuration>
	<script>
		<settings>
			<packageWatcher allow="True"/>
			<textConfigWatcher allow="True"/>
		</settings>
	</script>
	<visualization id="visu1">
		<pages>
			<page id="Page1" layoutId="MainLayout">
				<content id="Content1">
					<dataBinding id="Content1_bidning" commented="True"/>
					<eventBinding id="Content1_eventbidning" commented="True"/>
					<tmxFile id="Content1_tmxFile" commented="True"/>
				</content>
				<content id="Content2">
					<dataBinding id="Content2_bidning" commented="True"/>
					<eventBinding id="Content2_eventbidning" commented="True"/>
					<tmxFile id="Content2_tmxFile" commented="True"/>
				</content>
			</page>
			<page id="Page2" layoutId="MainLayout">
				<content id="Content3">
					<dataBinding id="Content3_bidning" commented="True"/>
					<eventBinding id="Content3_eventbidning" commented="True"/>
					<tmxFile id="Content3_tmxFile" commented="True"/>
				</content>
				<content id="Content4">
					<dataBinding id="Content4_bidning" commented="True"/>
					<eventBinding id="Content4_eventbidning" commented="True"/>
					<tmxFile id="Content4_tmxFile" commented="True"/>
				</content>
			</page>	
		</pages>
	</visualization>
</configuration>
```