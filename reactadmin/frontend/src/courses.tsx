import { DataTable, ReferenceManyField, Show, SimpleShowLayout, TextField, List } from 'react-admin';

export const CourseShow = () => (
    <Show disableAuthentication>
        <SimpleShowLayout>
            <TextField source="Wydział" />
            <TextField source="id" />
            <ReferenceManyField reference="kierunki" target="wydziały" label="Kierunki">
              <DataTable>
                <DataTable.Col source="id"/>
                <DataTable.Col source="Nazwa"/>
              </DataTable>
            </ReferenceManyField>
        </SimpleShowLayout>
    </Show>
);
export const CourseList = () => (
    <List disableAuthentication>
        <DataTable>
            <DataTable.Col source="Nazwa" />
            <DataTable.Col source="id" />
        </DataTable>
    </List>
);