USE CDC_Demo;
GO

EXEC sys.sp_cdc_enable_db;
GO

EXEC sys.sp_cdc_enable_table  
    @source_schema = N'dbo',  
    @source_name = N'Customer',  
    @role_name = NULL;
GO

EXEC sys.sp_cdc_enable_table  
    @source_schema = N'dbo',  
    @source_name = N'Product',  
    @role_name = NULL;
GO

EXEC sys.sp_cdc_enable_table  
    @source_schema = N'dbo',  
    @source_name = N'Order',  
    @role_name = NULL;
GO

EXEC sys.sp_cdc_enable_table  
    @source_schema = N'dbo',  
    @source_name = N'Inventory',  
    @role_name = NULL;
GO