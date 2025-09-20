import {
    Create,
    SimpleForm,
    ReferenceInput,
    TextInput,
    NumberInput,
    DataTable,
    List,
    Show,
    NumberField,
    TextField,
    SimpleShowLayout,
    Edit
} from "react-admin";

export const SubjectCreate = () => (
  <Create>
    <SimpleForm>
      <TextInput source="Nazwa" />
      <NumberInput source="Semestr"/>
      <NumberInput source="Poziom"/>
      <NumberInput source="ECTS"/>
      <TextInput source="Opis"/>
      <ReferenceInput source="Kierunek" reference="kierunki" />
    </SimpleForm>
  </Create>
);
export const PrzedmiotyList = () => (
    <List disableAuthentication>
        <DataTable>
            <DataTable.NumberCol source="Kierunek" />
            <DataTable.Col source="Nazwa" />
            <DataTable.NumberCol source="Semestr" />
            <DataTable.Col source="id" />
        </DataTable>
    </List>
);
export const PrzedmiotyShow = () => (
    <Show disableAuthentication>
        <SimpleShowLayout>
            <NumberField source="Kierunek" />
            <TextField source="Nazwa" />
            <NumberField source="Semestr" />
            <TextField source="id" />
        </SimpleShowLayout>
    </Show>
);
export const PrzedmiotyEdit = () => (
    <Edit>
        <SimpleForm>
            <TextField source="id"/>
            <ReferenceInput source="Kierunek" reference="kierunki" />
            <TextInput source="Nazwa" />
            <NumberInput source="Semestr" />
        </SimpleForm>
    </Edit>
);