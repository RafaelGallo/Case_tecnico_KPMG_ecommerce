let
    // Conecta no SQL Server LocalDB e pega a tabela dbo.vendas
    Fonte = Sql.Database("(localdb)\MSSQLLocalDB", "ecommerce"),
    dbo_vendas = Fonte{[Schema="dbo", Item="vendas"]}[Data],

    // Ajusta tipos
    #"Tipo Alterado" =
        Table.TransformColumnTypes(
            dbo_vendas,
            {
                {"idVenda", Int64.Type},
                {"cdCliente", Int64.Type},
                {"cdProduto", Int64.Type},
                {"cdVendedor", Int64.Type},
                {"valor", type number},
                {"dtVenda", type date}
            }
        ),

    // Ano / Mês / Dia
    #"Ano Adicionado" =
        Table.AddColumn(
            #"Tipo Alterado",
            "Ano",
            each Date.Year([dtVenda]),
            Int64.Type
        ),

    #"Mes Adicionado" =
        Table.AddColumn(
            #"Ano Adicionado",
            "Mes",
            each Date.Month([dtVenda]),
            Int64.Type
        ),

    #"Dia Adicionado" =
        Table.AddColumn(
            #"Mes Adicionado",
            "Dia",
            each Date.Day([dtVenda]),
            Int64.Type
        ),

    // Índice para acumular
    #"Indice Adicionado" =
        Table.AddIndexColumn(
            #"Dia Adicionado",
            "Index",
            1,
            1,
            Int64.Type
        ),

    // Coluna de valor acumulado
    #"Acumulado Adicionado" =
        Table.AddColumn(
            #"Indice Adicionado",
            "AcumuladoValor",
            each
                List.Sum(
                    List.FirstN(
                        #"Indice Adicionado"[valor],
                        [Index]
                    )
                ),
            type number
        ),
    #"Colunas Renomeadas" = Table.RenameColumns(#"Acumulado Adicionado",{{"idVenda", "Venda"}, {"cdCliente", "Cliente"}, {"cdProduto", "Produtos"}, {"cdVendedor", "Vendedor"}, {"dtVenda", "Data"}}),
    #"Colunas Reordenadas" = Table.ReorderColumns(#"Colunas Renomeadas",{"Index", "Venda", "Cliente", "Produtos", "Vendedor", "valor", "Data", "Ano", "Mes", "Dia", "AcumuladoValor"}),
    #"Colunas Renomeadas1" = Table.RenameColumns(#"Colunas Reordenadas",{{"AcumuladoValor", "Acumulado_Valor"}})

in
    #"Colunas Renomeadas1"

Total Vendas = SUM(vendas[valor])

Qtd Vendas = COUNTROWS(vendas)

Ticket Médio = DIVIDE([Total Vendas], [Qtd Vendas])

Vendas Acumuladas =
CALCULATE(
    [Total Vendas],
    FILTER(
        ALLSELECTED(vendas[dtVenda]),
        vendas[dtVenda] <= MAX(vendas[dtVenda])
    )
)

Total Vendedor =
CALCULATE(
    [Total Vendas],
    ALLEXCEPT(vendas, vendas[cdVendedor])
)

Total Vendedor =
CALCULATE(
    [Total Vendas],
    ALLEXCEPT('vendas', 'vendas'[cdVendedor])
)

Vendas Acumuladas =
CALCULATE(
    [Total Vendas],
    FILTER(
        ALLSELECTED('vendas'[dtVenda]),
        'vendas'[dtVenda] <= MAX('vendas'[dtVenda])
    )
)

Ticket Médio = DIVIDE([Total Vendas], [Qtd Vendas])

Qtd Vendas = COUNTROWS('vendas')

Total Vendas = SUM('vendas'[valor])
