import { DataTable, ReferenceManyField, Show, SimpleShowLayout, TextField, List } from 'react-admin';

export const KierunkiShow = () => (
    <Show disableAuthentication>
        <SimpleShowLayout>
            <TextField source="Kierunek" />
            <TextField source="id" />
            <ReferenceManyField reference="przedmioty" target="kierunki" label="Przedmioty">
              <DataTable>
                <DataTable.Col source="id"/>
                <DataTable.Col source="Kierunek"/>
                <DataTable.Col source="Semestr"/>
                <DataTable.Col source="Nazwa"/>
              </DataTable>
            </ReferenceManyField>
        </SimpleShowLayout>
    </Show>
);
export const KierunkiList = () => (
    <List disableAuthentication>
        <DataTable>
            <DataTable.Col source="Nazwa" />
            <DataTable.NumberCol source="Wydział" />
            <DataTable.Col source="id" />
        </DataTable>
    </List>
);